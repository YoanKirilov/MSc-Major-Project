from __future__ import annotations

import asyncio
import logging
from collections.abc import Callable
from ipaddress import IPv4Address
from time import monotonic
from typing import Any

from filelock import Timeout as StorageLockTimeout

from app.jobs.analysis import execute_analysis
from app.jobs.scheduling import ExecutionBudget, QueueCancelled, QueueExpired, capacity_slot
from app.jobs.transitions import close_unfinished, interrupted_document, mark_host_failure
from app.profiling.classifier import classify_device
from app.risk.engine import evaluate_device
from app.scanner.commands import (
    DEEP_PROFILE,
    DEEP_UDP_PORTS,
    PORTS,
    UDP_PORTS,
    discovery_command,
    host_command,
)
from app.scanner.diagnostics import FAILURE_ADVICE, process_failure
from app.scanner.mdns import browse_mdns
from app.scanner.network import (
    FreshNetworkReader,
    NetworkGuard,
    NetworkInterrupted,
    host_scan_interface,
    interruption_message,
)
from app.scanner.parser import (
    HostUnreachable,
    host_failure_detail,
    parse_discovery_details,
    parse_host,
)
from app.scanner.reverse_dns import NameResolution, ReverseDnsResolver
from app.scanner.runner import ProcessResult, run_process
from app.schemas.common import iso_z, utc_now
from app.schemas.scan import AnalysisProgress, HostAttempt, ScanDocument
from app.storage.json_store import JsonStore

logger = logging.getLogger(__name__)


class ScanSupervisor:
    def __init__(
        self,
        store: JsonStore,
        nmap_path: str = "nmap",
        process_runner=run_process,
        explanation_service=None,
        mdns_browser=browse_mdns,
        max_concurrent_scans: int = 5,
        pihole_client=None,
        app_config=None,
        name_resolver=None,
    ):
        # Separate job admission, scanner capacity and AI capacity, so five accepted jobs do not
        # become five simultaneous Nmap processes.
        self.store = store
        self.nmap_path = nmap_path
        self.process_runner = process_runner
        self.explanation_service = explanation_service
        self.mdns_browser = mdns_browser
        self.pihole_client = pihole_client
        self.app_config = app_config
        self.name_resolver = name_resolver or ReverseDnsResolver()
        self.max_concurrent_scans = max(1, max_concurrent_scans)
        self._tasks: dict[str, asyncio.Task] = {}
        self._analysis_tasks: dict[str, asyncio.Task] = {}
        self._cancel_events: dict[str, asyncio.Event] = {}
        self._scanner_activity: dict[str, dict] = {}
        self._network_reads = FreshNetworkReader()
        self._admission = asyncio.Lock()
        self._analysis_capacity = asyncio.Semaphore(1)
        self._host_capacity = asyncio.Semaphore(2)
        self._detail_capacity = asyncio.Semaphore(2)
        self.details_timeout_s = 30
        self.host_stage_timeout_s = 1800
        self.queue_timeout_s = 3600
        self.analysis_timeout_s = 900

    def is_active(self, scan_id: str | None = None) -> bool:
        if scan_id is not None:
            task = self._tasks.get(scan_id)
            return task is not None and not task.done()
        return any(not task.done() for task in self._tasks.values())

    def runtime_progress(self, scan_id):
        """Live operational status, never written into scan evidence or cached projections."""
        activity = self._scanner_activity.get(scan_id, {})
        return {
            "backend_checked_at": iso_z(utc_now()),
            "job_active": scan_id in self.active_scan_ids,
            "scanner_checks_running": activity.get("running", 0),
            "last_scanner_event_at": activity.get("last_event_at"),
            "last_scanner_event": activity.get("last_event"),
            "network_monitor": self._network_reads.diagnostics(),
        }

    async def _run_scanner(self, scan_id, args, timeout_s, cancel_event):
        activity = self._scanner_activity.setdefault(scan_id, {"running": 0})
        activity.update(
            running=activity["running"] + 1, last_event="started", last_event_at=iso_z(utc_now())
        )
        try:
            return await self.process_runner(args, timeout_s, cancel_event)
        finally:
            activity.update(
                running=max(0, activity["running"] - 1),
                last_event="returned",
                last_event_at=iso_z(utc_now()),
            )

    @property
    def active_scan_count(self) -> int:
        # A scan awaiting its automatic AI phase exists in both maps. Count its
        # admission once, but include standalone saved-report AI retries too.
        return len(self.active_scan_ids)

    @property
    def active_scan_ids(self) -> tuple[str, ...]:
        return tuple(
            dict.fromkeys(
                scan_id
                for tasks in (self._tasks, self._analysis_tasks)
                for scan_id, task in tasks.items()
                if not task.done()
            )
        )

    def has_capacity(self) -> bool:
        return self.active_scan_count < self.max_concurrent_scans

    def is_analysis_active(self, scan_id: str) -> bool:
        task = self._analysis_tasks.get(scan_id)
        return task is not None and not task.done()

    async def delete_reports(self, targets) -> list[dict]:
        """Serialize report removal with all scan/AI admission; never cancel a job."""
        from app.storage.report_trash import ReportTrash

        results = []
        async with self._admission:
            trash = ReportTrash(self.store)
            deadline = monotonic() + 40
            for target in targets:
                if target.scan_id in self.active_scan_ids:
                    results.append(
                        trash.result(
                            target.scan_id,
                            "active",
                            "This report is being used by a scan or explanation job. "
                            "Wait for it to finish.",
                        )
                    )
                elif monotonic() >= deadline:
                    results.append(
                        trash.result(
                            target.scan_id,
                            "unavailable",
                            "The removal time limit was reached. This report was not removed.",
                        )
                    )
                else:
                    results.append(await trash.delete(target, deadline=deadline))
        return results

    async def restore_reports(self, trash_ids) -> list[dict]:
        """Undo only managed removal receipts; restoration never overwrites evidence."""
        from app.storage.report_trash import ReportTrash

        results = []
        async with self._admission:
            trash = ReportTrash(self.store)
            deadline = monotonic() + 40
            for trash_id in trash_ids:
                if monotonic() >= deadline:
                    results.append(
                        {
                            "trash_id": trash_id,
                            "status": "unavailable",
                            "message": "The restore time limit was reached. "
                            "Try again after reloading.",
                        }
                    )
                else:
                    results.append(await trash.restore(trash_id, deadline=deadline))
        return results

    async def start(self, scan_id: str) -> None:
        # Serialise admission before creating the task, so concurrent requests cannot both take
        # the same remaining capacity.
        async with self._admission:
            if self.is_active(scan_id) or self.is_analysis_active(scan_id):
                raise RuntimeError("SCAN_BUSY")
            if not self.has_capacity():
                raise RuntimeError("SCAN_CAPACITY")
            cancel_event = asyncio.Event()
            self._cancel_events[scan_id] = cancel_event
            self._tasks[scan_id] = asyncio.create_task(self._run(scan_id, cancel_event))

    async def request_explanations(self, scan_id: str) -> None:
        """Reword a saved result without starting another network scan."""
        async with self._admission:
            if self.is_active(scan_id) or self.is_analysis_active(scan_id):
                raise RuntimeError("SCAN_BUSY")
            document = await self.store.load_scan(scan_id)
            if document.source != "live" or document.state not in {
                "completed",
                "partial",
                "failed",
                "cancelled",
            }:
                raise RuntimeError("SCAN_NOT_READY")
            if document.phase != "finished":
                raise RuntimeError("SCAN_NOT_READY")
            if self.explanation_service is None:
                raise RuntimeError("AI_NOT_CONFIGURED")
            if not self.has_capacity():
                raise RuntimeError("SCAN_CAPACITY")
            await self._checkpoint(
                scan_id,
                lambda current: current.model_copy(
                    update={
                        "phase": "analysis",
                        "state": "running",
                        "analysis_status": "running",
                        "analysis_error": None,
                        "analysis_progress": AnalysisProgress(total=len(current.findings) + 1),
                        "scan_outcome": current.scan_outcome or current.state,
                    }
                ),
            )
            self._analysis_tasks[scan_id] = asyncio.create_task(self._run_explanations(scan_id))

    async def refresh_guidance(self, scan_id: str, expected_revision: int) -> ScanDocument:
        from app.risk.guidance import refresh_guidance

        async with self._admission:
            if self.is_active(scan_id) or self.is_analysis_active(scan_id):
                raise RuntimeError("SCAN_BUSY")
            return await self.store.update_scan(scan_id, refresh_guidance, expected_revision)

    async def cancel(self, scan_id: str) -> bool:
        event = self._cancel_events.get(scan_id)
        task = self._analysis_tasks.get(scan_id)
        if event is None and (task is None or task.done()):
            return False
        if event is not None:
            event.set()
        if task is not None:
            task.cancel()
            await asyncio.gather(task, return_exceptions=True)
            current = await self.store.load_scan(scan_id)
            if current.phase == "analysis":
                # A task cancelled before its coroutine starts cannot run its finally block.
                await self._finish_explanations(scan_id, warning_code="AI_EXPLANATION_CANCELLED")
            self._analysis_tasks.pop(scan_id, None)
        return True

    async def shutdown(self) -> None:
        for event in self._cancel_events.values():
            event.set()
        for task in self._analysis_tasks.values():
            task.cancel()
        tasks = list(self._tasks.values())
        if tasks:
            await asyncio.gather(*tasks, return_exceptions=True)
        analysis_tasks = list(self._analysis_tasks.values())
        for task in analysis_tasks:
            task.cancel()
        if analysis_tasks:
            await asyncio.gather(*analysis_tasks, return_exceptions=True)
        self._tasks.clear()
        self._analysis_tasks.clear()
        self._cancel_events.clear()
        await self._network_reads.close()

    async def reconcile_incomplete(self) -> None:
        """Close persisted jobs that cannot survive a process restart."""
        # Close unfinished saved jobs on restart because their JSON records cannot restore
        # scanner processes that have already stopped.
        for scan_id in await self.store.list_incomplete_scan_ids():
            try:
                await self.store.finish_scan(
                    scan_id,
                    lambda current: self._interrupted_document(current),
                )
            except Exception:
                logger.exception("Failed to reconcile interrupted scan %s", scan_id)

    async def _checkpoint(self, scan_id: str, mutate: Callable[[Any], Any]) -> None:
        await self.store.update_scan(scan_id, mutate)

    async def _record_host_attempt(self, scan_id, ip, record):
        # Finish saving the attempt record before propagating cancellation, so final coverage
        # can explain what happened to that probe.
        def append(current):
            coverage = current.coverage.model_copy(deep=True)
            for target in coverage.targets:
                if target.ip == ip and not any(
                    item.attempt == record.attempt for item in target.attempt_details
                ):
                    target.attempt_details.append(record)
            return current.model_copy(update={"coverage": coverage})

        saving = asyncio.create_task(self._checkpoint(scan_id, append))
        try:
            await asyncio.shield(saving)
        except asyncio.CancelledError:
            # Finish this terminal record before the parent finalises coverage.
            await saving
            raise

    _close_unfinished = staticmethod(close_unfinished)

    async def _local_hostname(self, ip: str) -> NameResolution:
        return await self.name_resolver.lookup(ip)

    async def _enrich_names(self, scan_id: str, cancel_event: asyncio.Event) -> None:
        from app.scanner.names import add_mdns_names, add_name
        from app.scanner.pihole import apply_pihole_names

        document = await self.store.load_scan(scan_id)
        if cancel_event.is_set():
            return
        records = []
        warning = None
        if document.policy.get("pihole_enabled"):
            try:
                if self.pihole_client is None:
                    raise ValueError("Pi-hole is not configured")
                records = await asyncio.wait_for(
                    self.pihole_client.names(document.policy["allowed_network"]),
                    timeout=20,
                )
            except Exception:
                # Do not log external responses, URLs with credentials, or session IDs.
                warning = {
                    "code": "PIHOLE_UNAVAILABLE",
                    "message": (
                        "Pi-hole device names could not be read. Scan observations are "
                        "still available."
                    ),
                }

        def enrich(current):
            devices = [device.model_copy(deep=True) for device in current.devices]
            for device in devices:
                if device.hostname:
                    add_name(
                        device,
                        device.hostname,
                        device.hostname_source or "nmap",
                        device.observed_at,
                    )
                for observation in current.observations:
                    if observation.ip == device.ip:
                        add_mdns_names(device, observation)
            apply_pihole_names(devices, records)
            for device in devices:
                services = [item for item in current.services if item.device_id == device.device_id]
                device.profile = device.profile.model_validate(classify_device(device, services))
            return current.model_copy(
                update={
                    "devices": devices,
                    "warnings": [
                        *current.warnings,
                        *getattr(records, "warnings", []),
                        *([warning] if warning else []),
                    ],
                }
            )

        await self._checkpoint(scan_id, enrich)

    async def _known_host_announcements(self, scan_id, cancel_event):
        document = await self.store.load_scan(scan_id)
        if (
            document.target.get("mode") != "known_hosts"
            or not document.policy.get("mdns_enabled")
            or cancel_event.is_set()
        ):
            return
        try:
            observations = await asyncio.wait_for(
                self.mdns_browser(
                    document.policy["allowed_network"],
                    document.policy["mdns_interface_ip"],
                    cancel_event,
                    target_ips=set(document.target["hosts"]),
                    known_ips=set(document.target["hosts"]),
                ),
                timeout=7,
            )
            warnings = getattr(observations, "warnings", [])
            observations = [o for o in observations if o.ip in document.target["hosts"]]
            await self._checkpoint(
                scan_id,
                lambda current: current.model_copy(
                    update={
                        "observations": observations,
                        "warnings": [*current.warnings, *warnings],
                    }
                ),
            )
        except Exception:
            await self._checkpoint(
                scan_id,
                lambda current: current.model_copy(
                    update={
                        "warnings": [
                            *current.warnings,
                            {
                                "code": "MDNS_UNAVAILABLE",
                                "message": "Announcements could not be checked for this host.",
                            },
                        ]
                    }
                ),
            )

    async def _enrich_details(self, scan_id, cancel_event):
        from app.jobs.enrichment import enrich_details

        await enrich_details(
            self.store,
            scan_id,
            cancel_event,
            nmap_path=self.nmap_path,
            process_runner=self.process_runner,
            host_capacity=self._host_capacity,
            detail_capacity=self._detail_capacity,
            timeout_s=self.details_timeout_s,
        )

    _interrupted_document = staticmethod(interrupted_document)

    async def _run(self, scan_id: str, cancel_event: asyncio.Event) -> None:
        # Checkpoint each stage and monitor the authorised connection throughout the job, so
        # refresh recovery and interruption status use saved facts.
        network_monitor = None
        guard = None
        try:
            document = await self.store.load_scan(scan_id)
            settings = await self.store.load_settings()
            interface = document.policy.get("interface", settings.interface)
            retain_raw_xml = document.policy.get("retain_raw_xml", settings.retain_raw_xml)
            if document.policy.get("network_context"):
                from app.config import load_config
                from app.scanner.network import connection_snapshot

                config = self.app_config or load_config()
                guard = NetworkGuard(
                    document.policy["network_context"],
                    lambda: connection_snapshot(
                        config, document.policy["allowed_network"], interface, strict=True
                    ),
                    read_async=lambda: self._network_reads.read(
                        config, document.policy["allowed_network"], interface
                    ),
                    read_monitor_async=lambda: self._network_reads.read_monitor(
                        config,
                        document.policy["allowed_network"],
                        interface,
                        document.policy["network_context"],
                    ),
                )
                await guard.check()

                async def watch_network():
                    while not cancel_event.is_set():
                        await asyncio.sleep(2)
                        try:
                            await guard.monitor()
                        except NetworkInterrupted:
                            cancel_event.set()
                            return

                network_monitor = asyncio.create_task(watch_network())
            nmap_observed: set[str] = set()
            discovery_details = {}
            mdns_observed: set[str] = set()
            initial_phase = "queued"
            await self._checkpoint(
                scan_id,
                lambda current: current.model_copy(
                    update={
                        "state": "running",
                        "phase": initial_phase,
                        "started_at": iso_z(utc_now()),
                    }
                ),
            )
            target_hosts = tuple(document.target.get("hosts", []))
            if document.target.get("mode") == "discover":
                cidr = document.target.get("cidr")
                async with capacity_slot(
                    self._host_capacity, timeout_s=self.queue_timeout_s, cancel_event=cancel_event
                ):
                    if guard:
                        await guard.check()
                    await self._checkpoint(
                        scan_id, lambda current: current.model_copy(update={"phase": "discovery"})
                    )
                    result = await self._run_scanner(
                        scan_id,
                        discovery_command(self.nmap_path, cidr, interface),
                        45,
                        cancel_event,
                    )
                if retain_raw_xml and result.stdout:
                    await self.store.save_raw_output(scan_id, "discovery.xml", result.stdout)
                if result.cancelled:
                    cancel_event.set()
                    target_hosts = ()
                elif result.timed_out or result.overflow or result.returncode != 0:
                    raise RuntimeError("Discovery did not complete")
                if not cancel_event.is_set():
                    candidates = tuple(target.ip for target in document.coverage.targets)
                    discovery_details = parse_discovery_details(result.stdout, candidates)
                    nmap_observed = set(discovery_details)
                    observations = []
                    if document.policy.get("mdns_enabled"):
                        try:
                            observations = await self.mdns_browser(
                                document.policy["allowed_network"],
                                document.policy["mdns_interface_ip"],
                                cancel_event,
                                target_ips=set(candidates),
                                known_ips=nmap_observed,
                            )
                            mdns_warnings = getattr(observations, "warnings", [])
                            if mdns_warnings:
                                await self._checkpoint(
                                    scan_id,
                                    lambda current: current.model_copy(
                                        update={"warnings": [*current.warnings, *mdns_warnings]}
                                    ),
                                )
                            observations = [item for item in observations if item.ip in candidates]
                            mdns_observed = {
                                item.ip for item in observations if item.ip in candidates
                            }
                        except Exception:
                            logger.exception("mDNS discovery failed for scan %s", scan_id)
                            await self._checkpoint(
                                scan_id,
                                lambda current: current.model_copy(
                                    update={
                                        "warnings": [
                                            *current.warnings,
                                            {
                                                "code": "MDNS_UNAVAILABLE",
                                                "message": (
                                                    "Extra device announcements could not be "
                                                    "checked; Nmap results "
                                                    "remain available."
                                                ),
                                            },
                                        ],
                                    }
                                ),
                            )
                    observed = nmap_observed | mdns_observed
                    target_hosts = (
                        tuple(sorted(observed, key=IPv4Address))
                        if not cancel_event.is_set()
                        else ()
                    )

                    def commit_discovery(current):
                        coverage = current.coverage.model_copy(deep=True)
                        for target in coverage.targets:
                            if target.ip in observed:
                                identity = discovery_details.get(target.ip, {})
                                target.discovery_mac = identity.get("mac")
                                target.discovery_hostname = identity.get("hostname")
                                target.discovery_vendor = identity.get("vendor")
                                target.discovery_status = "observed"
                                target.service_status = "pending"
                                target.discovery_sources = [
                                    source
                                    for source, found in (
                                        ("nmap", nmap_observed),
                                        ("mdns", mdns_observed),
                                    )
                                    if target.ip in found
                                ]
                            else:
                                target.discovery_status = "not_seen"
                                target.service_status = "skipped"
                                target.reason_code = "not_observed"
                        coverage.discovered_count = len(observed)
                        coverage.discovery_complete = True
                        coverage.service_skipped_count = len(coverage.targets) - len(observed)
                        return current.model_copy(
                            update={
                                "phase": "service_scan",
                                "coverage": coverage,
                                "observations": observations,
                            }
                        )

                    if not cancel_event.is_set():
                        await self._checkpoint(scan_id, commit_discovery)
            elif not cancel_event.is_set():
                await self._checkpoint(
                    scan_id,
                    lambda current: current.model_copy(
                        update={
                            "phase": "queued",
                            "coverage": current.coverage.model_copy(
                                update={"discovery_complete": False}
                            ),
                        }
                    ),
                )

            async def check_host(ip):
                if cancel_event.is_set():
                    return

                def mark_running(current, ip=ip):
                    coverage = current.coverage.model_copy(deep=True)
                    for target in coverage.targets:
                        if target.ip == ip:
                            target.service_status = "running"
                            target.reason_code = None
                    return current.model_copy(
                        update={"coverage": coverage, "phase": "service_scan"}
                    )

                await self._checkpoint(scan_id, mark_running)
                profile = document.policy.get("profile", "light")
                deep = profile == DEEP_PROFILE
                probe_interface = host_scan_interface(
                    ip, interface, document.policy.get("network_context")
                )
                if interface and probe_interface is None:
                    await self._checkpoint(
                        scan_id,
                        lambda current: (
                            current.model_copy(
                                update={
                                    "warnings": [
                                        *current.warnings,
                                        {
                                            "code": "SELF_SCAN_LOCAL_ROUTING",
                                            "message": (
                                                "This scan includes the computer running the app. "
                                                "It uses local routing to check itself; "
                                                "the services "
                                                "another device can reach may differ."
                                            ),
                                        },
                                    ]
                                }
                            )
                            if not any(
                                w.get("code") == "SELF_SCAN_LOCAL_ROUTING" for w in current.warnings
                            )
                            else current
                        ),
                    )
                parsed = None
                parse_error_code = "HOST_RESULT_INVALID"
                parse_error_detail = None
                for attempt in range(1, 3):
                    if guard:
                        await guard.check()

                    def mark_attempt(current, attempt=attempt):
                        coverage = current.coverage.model_copy(deep=True)
                        for target in coverage.targets:
                            if target.ip == ip:
                                if target.attempts == 0:
                                    coverage.service_attempted_count += 1
                                target.attempts = attempt
                                target.reason_code = "retrying" if attempt > 1 else None
                        return current.model_copy(update={"coverage": coverage})

                    await self._checkpoint(scan_id, mark_attempt)
                    attempt_started = monotonic()
                    try:
                        result: ProcessResult = await self._run_scanner(
                            scan_id,
                            host_command(
                                self.nmap_path,
                                ip,
                                DEEP_PROFILE if deep else "light",
                                probe_interface,
                            ),
                            960 if deep else 210,
                            cancel_event,
                        )
                    except (asyncio.CancelledError, Exception) as exc:
                        await self._record_host_attempt(
                            scan_id,
                            ip,
                            HostAttempt(
                                attempt=attempt,
                                duration_s=max(0, round(monotonic() - attempt_started, 3)),
                                exit_code=None,
                                outcome="NETWORK_INTERRUPTED"
                                if guard and guard.failed
                                else "HOST_SCAN_CANCELLED"
                                if isinstance(exc, asyncio.CancelledError)
                                else "HOST_SCAN_FAILED",
                            ),
                        )
                        raise
                    if not process_failure(result) and not cancel_event.is_set():
                        try:
                            parsed = parse_host(
                                result.stdout,
                                ip,
                                scan_id,
                                ("nmap_discovery" if ip in nmap_observed else "mdns_advertisement")
                                if document.target.get("mode") == "discover"
                                else "known_host",
                                profile_tcp_ports=PORTS if not deep else range(1, 65536),
                                profile_udp_ports=UDP_PORTS if not deep else DEEP_UDP_PORTS,
                                fill_unknown=not deep,
                            )
                        except ValueError as exc:
                            parse_error_detail = host_failure_detail(exc)
                            parse_error_code = (
                                "HOST_UNREACHABLE"
                                if isinstance(exc, HostUnreachable)
                                else "HOST_SCAN_TIMEOUT"
                                if "timed out" in str(exc)
                                else "HOST_RESULT_INVALID"
                            )
                    outcome = (
                        "NETWORK_INTERRUPTED"
                        if guard and guard.failed
                        else process_failure(result)
                        or ("completed" if parsed else parse_error_code)
                    )

                    await self._record_host_attempt(
                        scan_id,
                        ip,
                        HostAttempt(
                            attempt=attempt,
                            duration_s=max(0, round(result.duration_s, 3)),
                            exit_code=result.returncode,
                            outcome=outcome,
                        ),
                    )
                    if retain_raw_xml and result.stdout:
                        await self.store.save_raw_output(
                            scan_id,
                            f"host-{ip.replace('.', '-')}-attempt-{attempt}.xml",
                            result.stdout,
                        )
                    if cancel_event.is_set() or outcome not in {
                        "HOST_SCAN_TIMEOUT",
                        "HOST_UNREACHABLE",
                        "HOST_RESULT_INVALID",
                    }:
                        break
                if retain_raw_xml and result.stdout:
                    await self.store.save_raw_output(
                        scan_id, f"host-{ip.replace('.', '-')}.xml", result.stdout
                    )
                if result.cancelled or cancel_event.is_set():
                    cancel_event.set()
                    await self._checkpoint(
                        scan_id,
                        lambda current, ip=ip: self._mark_host_failure(
                            current,
                            ip,
                            "cancelled",
                            "NETWORK_INTERRUPTED"
                            if guard and guard.failed
                            else "HOST_SCAN_CANCELLED",
                            cancelled=True,
                        ),
                    )
                    return
                if result.timed_out or result.overflow or result.returncode != 0:
                    status = "timed_out" if result.timed_out else "failed"
                    failure_code = process_failure(result) or "HOST_SCAN_FAILED"
                    await self._checkpoint(
                        scan_id,
                        lambda current, ip=ip, status=status: self._mark_host_failure(
                            current,
                            ip,
                            status,
                            failure_code,
                            detail=FAILURE_ADVICE.get(failure_code),
                        ),
                    )
                    return
                if parsed is None:
                    await self._checkpoint(
                        scan_id,
                        lambda current, ip=ip: self._mark_host_failure(
                            current,
                            ip,
                            "timed_out" if parse_error_code == "HOST_SCAN_TIMEOUT" else "failed",
                            parse_error_code,
                            detail=parse_error_detail,
                        ),
                    )
                    return
                device, services = parsed
                identity = discovery_details.get(ip, {})
                from app.scanner.names import normalise_mac

                compatible = (
                    not device.mac
                    or not identity.get("mac")
                    or normalise_mac(device.mac) == normalise_mac(identity["mac"])
                )
                if compatible:
                    device.mac = device.mac or identity.get("mac")
                    device.vendor = device.vendor or identity.get("vendor")
                if ip in nmap_observed or ip in mdns_observed:
                    if ip in nmap_observed:
                        device.reachability = "observed"
                    elif device.reachability != "observed":
                        device.reachability = "advertised"
                    device.reachability_evidence = sorted(
                        set(
                            [
                                *device.reachability_evidence,
                                "nmap_discovery_response"
                                if ip in nmap_observed
                                else "mdns_advertisement",
                            ]
                        )
                    )
                from app.scanner.names import add_name

                if device.hostname:
                    add_name(device, device.hostname, "nmap", device.observed_at)
                    device.hostname_observed_at = device.observed_at
                if compatible:
                    add_name(device, identity.get("hostname"), "nmap_discovery", device.observed_at)
                resolved_name = await self._local_hostname(ip)
                if isinstance(resolved_name, NameResolution):
                    device.name_diagnostics.append(resolved_name.diagnostic)
                    hostname = resolved_name.hostname
                else:
                    hostname = resolved_name  # Injected legacy/synthetic resolver.
                add_name(device, hostname, "reverse_dns", device.observed_at)
                device.profile = device.profile.model_validate(classify_device(device, services))
                findings = evaluate_device(device, services, profile=document.policy.get("profile"))

                def commit(current, device=device, services=services, findings=findings, ip=ip):
                    coverage = current.coverage.model_copy(deep=True)
                    coverage.service_completed_count += 1
                    for target in coverage.targets:
                        if target.ip == ip:
                            target.service_status = "completed"
                            target.reason_code = None
                    return current.model_copy(
                        update={
                            "devices": [*current.devices, device],
                            "services": [*current.services, *services],
                            "findings": [*current.findings, *findings],
                            "coverage": coverage,
                        }
                    )

                await self._checkpoint(scan_id, commit)

            remaining_hosts = iter(target_hosts)
            execution_budget = ExecutionBudget(self.host_stage_timeout_s)

            async def worker():
                while not cancel_event.is_set():
                    ip = next(remaining_hosts, None)
                    if ip is None:
                        return
                    async with capacity_slot(
                        self._host_capacity,
                        timeout_s=self.queue_timeout_s,
                        cancel_event=cancel_event,
                    ):
                        async with execution_budget.run():
                            await check_host(ip)

            workers = [asyncio.create_task(worker()) for _ in range(min(2, len(target_hosts)))]
            try:
                await asyncio.gather(*workers)
            finally:
                for task in workers:
                    if not task.done():
                        task.cancel()
                await asyncio.gather(*workers, return_exceptions=True)
            if not cancel_event.is_set():
                await self._checkpoint(
                    scan_id,
                    lambda current: current.model_copy(update={"phase": "enrichment"}),
                )
            if guard:
                await guard.check()
            await self._known_host_announcements(scan_id, cancel_event)
            await self._enrich_names(scan_id, cancel_event)
            if guard:
                await guard.check()
            await self._enrich_details(scan_id, cancel_event)
            if guard:
                await guard.check()
            if network_monitor:
                network_monitor.cancel()
                await asyncio.gather(network_monitor, return_exceptions=True)
            latest = await self.store.load_scan(scan_id)
            if cancel_event.is_set():
                await self._checkpoint(
                    scan_id,
                    lambda current: self._close_unfinished(
                        current, "host_scan_cancelled", cancelled=True
                    ),
                )
                final_state = "cancelled"
            elif latest.coverage.service_failed_count:
                final_state = "partial" if latest.coverage.service_completed_count else "failed"
            else:
                final_state = "completed"
            should_explain = final_state != "cancelled" and self.explanation_service is not None
            await self._checkpoint(
                scan_id,
                lambda current: current.model_copy(
                    update={
                        "state": "running" if should_explain else final_state,
                        "scan_outcome": final_state,
                        "analysis_status": "running" if should_explain else "not_started",
                        "analysis_progress": AnalysisProgress(total=len(current.findings) + 1)
                        if should_explain
                        else None,
                        "phase": "analysis" if should_explain else "finished",
                        "finished_at": None if should_explain else iso_z(utc_now()),
                        "coverage": current.coverage.model_copy(
                            update={
                                "service_stage_complete": not cancel_event.is_set()
                                and not current.coverage.service_failed_count,
                            }
                        ),
                    }
                ),
            )
            if should_explain:
                self._analysis_tasks[scan_id] = asyncio.create_task(self._run_explanations(scan_id))
                await self._analysis_tasks[scan_id]
        except QueueCancelled:
            interrupted = bool(guard and guard.failed)
            await self.store.finish_scan(
                scan_id,
                lambda current: self._close_unfinished(
                    current,
                    "network_interrupted" if interrupted else "host_scan_cancelled",
                    cancelled=not interrupted,
                ).model_copy(
                    update={
                        "state": ("partial" if current.devices else "failed")
                        if interrupted
                        else "cancelled",
                        "phase": "finished",
                        "finished_at": iso_z(utc_now()),
                        "errors": [
                            *current.errors,
                            *(
                                [
                                    {
                                        "code": "NETWORK_INTERRUPTED",
                                        "message": interruption_message(guard.failure_reason),
                                        "reason": guard.failure_reason,
                                        "device_id": None,
                                    }
                                ]
                                if interrupted
                                else []
                            ),
                        ],
                    }
                ),
            )
            if interrupted and self.explanation_service is not None:
                await self.request_analysis_after_failure(scan_id)
        except asyncio.CancelledError:
            # The analysis task persists its cancellation state before propagating.
            pass
        except Exception as exc:
            logger.exception("Scan %s failed", scan_id)
            from app.storage.json_store import DocumentTooLarge

            code = (
                "NETWORK_INTERRUPTED"
                if isinstance(exc, NetworkInterrupted)
                else "SCAN_QUEUE_EXPIRED"
                if isinstance(exc, QueueExpired)
                else "RESULT_SIZE_LIMIT"
                if isinstance(exc, DocumentTooLarge)
                else "STORAGE_BUSY"
                if isinstance(exc, StorageLockTimeout)
                else "SCAN_TIME_LIMIT"
                if isinstance(exc, TimeoutError)
                else "SCAN_FAILED"
            )
            interruption_reason = exc.reason if isinstance(exc, NetworkInterrupted) else None
            await self.store.finish_scan(
                scan_id,
                lambda current: self._close_unfinished(current, code.lower()).model_copy(
                    update={
                        "state": "failed" if not current.devices else "partial",
                        "phase": "finished",
                        "finished_at": iso_z(utc_now()),
                        "errors": [
                            *current.errors,
                            {
                                "code": code,
                                "message": interruption_message(interruption_reason)
                                if code == "NETWORK_INTERRUPTED"
                                else (
                                    "The scan waited too long for scanner capacity. Some checks "
                                    "never started; saved observations remain available."
                                )
                                if code == "SCAN_QUEUE_EXPIRED"
                                else (
                                    "The result reached the storage limit; "
                                    "earlier observations are "
                                    "saved."
                                )
                                if code == "RESULT_SIZE_LIMIT"
                                else (
                                    "The device-check time limit was reached; "
                                    "saved results remain available."
                                )
                                if code == "SCAN_TIME_LIMIT"
                                else (
                                    "Saving was interrupted because report storage was busy; "
                                    "earlier saved observations remain available."
                                )
                                if code == "STORAGE_BUSY"
                                else "The scan did not complete.",
                                "reason": interruption_reason,
                                "device_id": None,
                            },
                        ],
                    }
                ),
            )
            if (
                code != "RESULT_SIZE_LIMIT"
                and self.explanation_service is not None
                and (not cancel_event.is_set() or code == "NETWORK_INTERRUPTED")
            ):
                await self.request_analysis_after_failure(scan_id)
        finally:
            if network_monitor:
                network_monitor.cancel()
                await asyncio.gather(network_monitor, return_exceptions=True)
            self._cancel_events.pop(scan_id, None)
            self._tasks.pop(scan_id, None)
            self._scanner_activity.pop(scan_id, None)

    async def _run_explanations(self, scan_id: str) -> None:
        try:
            await execute_analysis(
                scan_id=scan_id,
                service=self.explanation_service,
                capacity=self._analysis_capacity,
                checkpoint=self._checkpoint,
                finish=self._finish_explanations,
                queue_timeout_s=self.queue_timeout_s,
                timeout_s=self.analysis_timeout_s,
            )
        finally:
            self._analysis_tasks.pop(scan_id, None)

    async def _finish_explanations(self, scan_id: str, warning_code: str | None = None) -> None:
        def finish(current):
            ready = not warning_code and current.analysis_status == "ready"
            cancelled = warning_code == "AI_EXPLANATION_CANCELLED"
            return current.model_copy(
                update={
                    "phase": "finished",
                    "finished_at": iso_z(utc_now()),
                    "state": "cancelled" if cancelled else (current.scan_outcome or "completed"),
                    "analysis_status": "ready" if ready else "failed",
                    "analysis_progress": current.analysis_progress.model_copy(
                        update={"state": "finished", "active": 0}
                    )
                    if current.analysis_progress
                    else None,
                    "analysis_error": None
                    if ready
                    else warning_code or current.analysis_error or "invalid_provider_response",
                }
            )

        try:
            await self.store.finish_scan(scan_id, finish)
        except (FileNotFoundError, ValueError):
            logger.warning("Could not finalize AI explanation state for scan %s", scan_id)

    async def request_analysis_after_failure(self, scan_id: str) -> None:
        await self._checkpoint(
            scan_id,
            lambda current: current.model_copy(
                update={
                    "scan_outcome": current.state,
                    "state": "running",
                    "phase": "analysis",
                    "analysis_status": "running",
                    "finished_at": None,
                    "analysis_progress": AnalysisProgress(total=len(current.findings) + 1),
                }
            ),
        )
        self._analysis_tasks[scan_id] = asyncio.create_task(self._run_explanations(scan_id))
        await self._analysis_tasks[scan_id]

    _mark_host_failure = staticmethod(mark_host_failure)
