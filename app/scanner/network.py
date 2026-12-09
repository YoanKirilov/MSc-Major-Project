"""Read-only local connection snapshots; no device probes or scope changes."""

import asyncio
import json
import logging
import os
import subprocess
import threading
from copy import deepcopy
from ipaddress import IPv4Address, ip_network
from time import monotonic

from app.process_options import quiet_process_options


class SnapshotUnavailable(Exception):
    """A local query failed; this is not proof that the network changed."""

    def __init__(self, reason):
        self.reason = reason
        super().__init__(reason)


_windows_query_lock = threading.Lock()
_windows_query_generation = 0
_windows_query_result = None
_windows_query_error = None


def windows_connections(*, strict=False):
    """Share overlapping reads across jobs/status calls, never cache later reads."""
    global _windows_query_generation, _windows_query_result, _windows_query_error
    requested_generation = _windows_query_generation
    if not _windows_query_lock.acquire(timeout=10):
        if strict:
            raise SnapshotUnavailable("adapter_query_busy")
        return None
    try:
        if _windows_query_generation == requested_generation:
            try:
                _windows_query_result = _query_windows_connections()
                _windows_query_error = None
            except SnapshotUnavailable as exc:
                _windows_query_result = None
                _windows_query_error = exc.reason
            _windows_query_generation += 1
        if _windows_query_error and strict:
            raise SnapshotUnavailable(_windows_query_error)
        return deepcopy(_windows_query_result)
    finally:
        _windows_query_lock.release()


def _query_windows_connections():
    """Read once or raise a diagnostic; the public wrapper owns fallback policy."""
    # Avoid Get-NetIPConfiguration's expensive all-family aggregate. Read only
    # the IPv4/profile/default-route facts the guard uses, in one bounded process.
    # Stop on any cmdlet error: a partial snapshot must never authorise probing.
    command = (
        "$ErrorActionPreference='Stop'; "
        "$taskConnected=@(Get-NetIPInterface -AddressFamily IPv4 "
        "-ConnectionState Connected | Select-Object -ExpandProperty InterfaceIndex); "
        "$taskAddresses=@(Get-NetIPAddress -AddressFamily IPv4); "
        "$taskRoutes=@(Get-NetRoute -AddressFamily IPv4 | "
        "Where-Object { $_.DestinationPrefix -eq '0.0.0.0/0' }); "
        "$taskProfiles=@(Get-NetConnectionProfile); "
        "@($taskAddresses | Where-Object { $taskConnected -contains $_.InterfaceIndex } | "
        "Group-Object InterfaceIndex | ForEach-Object { "
        "$taskIndex=[int]$_.Name; "
        "$taskProfile=@($taskProfiles | Where-Object { $_.InterfaceIndex -eq $taskIndex }); "
        "if ($taskProfile.Count -gt 1) { throw 'Ambiguous connection profile' }; "
        "[pscustomobject]@{ Index=$taskIndex; "
        "Profile=if ($taskProfile.Count -eq 1) { $taskProfile[0].Name } else { $null }; "
        "Addresses=@($_.Group | Select-Object IPAddress,PrefixLength); "
        "Gateways=@($taskRoutes | Where-Object { $_.InterfaceIndex -eq $taskIndex } | "
        "Select-Object -ExpandProperty NextHop) } }) | ConvertTo-Json -Depth 5 -Compress"
    )
    try:
        result = subprocess.run(
            ["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", command],
            capture_output=True,
            text=True,
            timeout=8,
            check=False,
            **quiet_process_options(),
        )
        if result.returncode:
            raise SnapshotUnavailable("adapter_query_failed")
        if len(result.stdout) > 100_000:
            raise SnapshotUnavailable("adapter_output_invalid")
        return _connection_rows(json.loads(result.stdout))
    except subprocess.TimeoutExpired as exc:
        raise SnapshotUnavailable("adapter_query_timeout") from exc
    except ValueError as exc:
        raise SnapshotUnavailable("adapter_output_invalid") from exc
    except (OSError, subprocess.SubprocessError) as exc:
        raise SnapshotUnavailable("adapter_query_failed") from exc


def _connection_rows(value):
    """Validate and order adapter facts so enumeration order is not a change."""
    rows = [value] if isinstance(value, dict) else value
    if not isinstance(rows, list) or len(rows) > 256:
        raise SnapshotUnavailable("adapter_output_invalid")
    result, indices = [], set()
    try:
        for row in rows:
            if not isinstance(row, dict) or set(row) != {
                "Index",
                "Profile",
                "Addresses",
                "Gateways",
            }:
                raise ValueError("invalid connection fields")
            index, profile = row["Index"], row["Profile"]
            if type(index) is not int or index < 1 or index in indices:
                raise ValueError("invalid or duplicate interface index")
            if profile is not None and (not isinstance(profile, str) or len(profile) > 1024):
                raise ValueError("invalid connection profile")
            if not isinstance(row["Addresses"], list) or not isinstance(row["Gateways"], list):
                raise ValueError("invalid connection arrays")
            addresses = []
            for address in row["Addresses"]:
                if not isinstance(address, dict) or set(address) != {"IPAddress", "PrefixLength"}:
                    raise ValueError("invalid address fields")
                ip, prefix = address["IPAddress"], address["PrefixLength"]
                if not isinstance(ip, str) or type(prefix) is not int or not 0 <= prefix <= 32:
                    raise ValueError("invalid address or prefix")
                addresses.append({"IPAddress": str(IPv4Address(ip)), "PrefixLength": prefix})
            gateways = row["Gateways"]
            if not all(isinstance(gateway, str) for gateway in gateways):
                raise ValueError("invalid gateway")
            result.append(
                {
                    "Index": index,
                    "Profile": profile,
                    "Addresses": sorted(
                        addresses, key=lambda a: (a["IPAddress"], a["PrefixLength"])
                    ),
                    "Gateways": sorted({str(IPv4Address(gateway)) for gateway in gateways}),
                }
            )
            indices.add(index)
    except (ValueError, TypeError) as exc:
        raise SnapshotUnavailable("adapter_output_invalid") from exc
    return sorted(result, key=lambda row: row["Index"])


def connection_snapshot(config, scope, interface=None, *, strict=False):
    from app.config import detect_private_network, nmap_interface_diagnostic

    bound = nmap_interface_diagnostic(config, scope, interface)
    if not bound.get("address"):
        if strict:
            reason = bound.get("reason")
            # Persist only known local diagnostics, never arbitrary process output.
            allowed = {
                "scanner_unavailable",
                "invalid_scope",
                "list_timeout",
                "list_failed",
                "list_unavailable",
                "list_output_invalid",
                "multiple_matches",
                "interface_unavailable",
                "scope_unmatched",
            }
            raise SnapshotUnavailable(
                reason if isinstance(reason, str) and reason in allowed else "interface_unavailable"
            )
        return None
    snapshot = {"address": bound["address"], "interface": bound.get("interface", interface)}
    if os.name == "nt":
        return _windows_snapshot(snapshot, strict=strict)
    snapshot["default_network"] = detect_private_network()
    if not snapshot["default_network"]:
        if strict:
            raise SnapshotUnavailable("route_unavailable")
        return None
    return snapshot


def _windows_snapshot(bound, *, strict):
    rows = windows_connections(strict=True) if strict else windows_connections()
    if rows is None:
        return None
    matched = [
        row
        for row in rows
        if any(a.get("IPAddress") == bound["address"] for a in (row.get("Addresses") or []))
    ]
    if len(matched) != 1:
        if strict:
            raise SnapshotUnavailable("interface_ambiguous")
        return None
    return {
        **bound,
        "connection": matched[0],
        "routed_connections": sorted(
            [row for row in rows if any(row.get("Gateways") or [])],
            key=lambda row: str(row.get("Index")),
        ),
    }


def connection_observation(config, scope, interface, expected):
    """Fresh OS facts during a probe; a new probe still needs full Nmap binding.

    No saved connection facts are returned as a successful observation. Only the
    previously bound address/alias select the OS view to compare with the guard.
    Older/other-platform contexts retain the original full verification path.
    """
    if os.name != "nt" or not isinstance(expected.get("connection"), dict):
        return connection_snapshot(config, scope, interface, strict=True)
    try:
        address = IPv4Address(expected["address"])
        if address not in ip_network(scope, strict=True) or expected["interface"] != interface:
            raise ValueError("Invalid bound observation")
    except (KeyError, TypeError, ValueError) as exc:
        raise SnapshotUnavailable("interface_unavailable") from exc
    return _windows_snapshot({"address": str(address), "interface": interface}, strict=True)


class NetworkInterrupted(Exception):
    def __init__(self, reason="snapshot_unavailable"):
        self.reason = reason
        super().__init__(reason)


def interruption_message(reason):
    if reason == "network_changed":
        cause = "The network connection changed."
    elif reason == "monitor_delayed":
        cause = "Network monitoring was delayed; the computer may have been suspended."
    elif reason == "list_timeout":
        cause = "The app took too long to read the local network interfaces."
    elif reason in {"list_unavailable", "list_failed", "list_output_invalid"}:
        cause = "The app could not read the local network interfaces."
    elif reason == "multiple_matches":
        cause = "More than one local network interface matched the authorised range."
    elif reason == "scope_unmatched":
        cause = "The authorised range did not match a local network interface."
    else:
        cause = "The app could not verify the current network connection."
    return (
        cause + " Scanning stopped. Confirm your home network before retrying; "
        "saved observations remain available."
    )


def host_scan_interface(ip, interface, context):
    """Let Windows route self-scans locally; keep remote probes adapter-bound.

    The caller must retain the network guard using the original bound interface.
    Only the exact address in that verified snapshot qualifies for this exception.
    """
    if (
        os.name == "nt"
        and isinstance(context, dict)
        and context.get("address") == ip
        and context.get("interface") == interface
    ):
        return None
    return interface


class FreshNetworkReader:
    """Share only in-flight reads between jobs; never cache authorisation."""

    def __init__(self):
        self._pending = {}
        self.query_count = 0
        self.shared_count = 0
        self.binding_queries = 0
        self.connection_queries = 0
        self.last_query = {}

    async def read(self, config, scope, interface):
        key = ("binding", config.nmap_path, scope, interface)
        return await self._shared(
            key, lambda: connection_snapshot(config, scope, interface, strict=True), "binding"
        )

    async def read_monitor(self, config, scope, interface, expected):
        if os.name != "nt" or not isinstance(expected.get("connection"), dict):
            return await self.read(config, scope, interface)
        key = ("connection", config.nmap_path, scope, interface, expected.get("address"))
        return await self._shared(
            key, lambda: connection_observation(config, scope, interface, expected), "connection"
        )

    async def _shared(self, key, query, kind):
        task = self._pending.get(key)
        if task is None or task.done():
            task = asyncio.create_task(self._query(query, kind))
            self._pending[key] = task

            def finished(done):
                if self._pending.get(key) is done:
                    self._pending.pop(key, None)
                if not done.cancelled():
                    done.exception()  # Retrieve failures even if every waiter left.

            task.add_done_callback(finished)
        else:
            self.shared_count += 1
        # Cancelling one scan must not cancel another scan's fresh observation.
        return await asyncio.shield(task)

    async def _query(self, query, kind):
        requested = monotonic()
        self.query_count += 1
        if kind == "binding":
            self.binding_queries += 1
        else:
            self.connection_queries += 1
        timing = {"state": "running", "query_kind": kind}

        def read():
            started = monotonic()
            timing["executor_queue_ms"] = round((started - requested) * 1000)
            try:
                return query()
            finally:
                timing["query_ms"] = round((monotonic() - started) * 1000)

        try:
            observed = await asyncio.to_thread(read)
            timing["state"] = "ready"
            return observed
        except SnapshotUnavailable as exc:
            timing.update(state="unavailable", reason=exc.reason)
            raise
        except Exception:
            timing.update(state="unavailable", reason="snapshot_query_failed")
            raise
        finally:
            timing["elapsed_ms"] = round((monotonic() - requested) * 1000)
            self.last_query = timing
            if timing["state"] == "unavailable":
                logging.getLogger(__name__).warning("Local network observation failed: %s", timing)

    def diagnostics(self):
        return {
            "queries": self.query_count,
            "shared_reads": self.shared_count,
            "binding_queries": self.binding_queries,
            "connection_queries": self.connection_queries,
            **self.last_query,
        }

    async def close(self):
        await asyncio.gather(*self._pending.values(), return_exceptions=True)


class NetworkGuard:
    def __init__(self, expected, read_context, *, read_async=None, read_monitor_async=None):
        self.expected = expected
        self.read_context = read_context
        self.read_async = read_async
        self.read_monitor_async = read_monitor_async
        self.last_tick = monotonic()
        self.failed = False
        self.failure_reason = None
        self._lock = asyncio.Lock()
        self._generation = 0
        self._binding_generation = 0

    def _fail(self, reason):
        self.failed = True
        self.failure_reason = reason
        raise NetworkInterrupted(reason)

    async def check(self):
        await self._check(monitor=False)

    async def monitor(self):
        await self._check(monitor=True)

    async def _check(self, *, monitor):
        monitor = monitor and self.read_monitor_async is not None
        requested_generation = self._generation if monitor else self._binding_generation
        async with self._lock:
            if self.failed:
                raise NetworkInterrupted(self.failure_reason)
            now = monotonic()
            # Check suspension even when sharing an overlapping successful read.
            if now - self.last_tick > 45:
                self._fail("monitor_delayed")
            # A clock tick is not a unique request ID (especially on Python 3.12
            # Windows). Only callers already waiting on this read may share it.
            generation = self._generation if monitor else self._binding_generation
            if generation != requested_generation:
                return
            self.last_tick = now
            try:
                observed = (
                    await self.read_monitor_async()
                    if monitor
                    else await self.read_async()
                    if self.read_async is not None
                    else await asyncio.to_thread(self.read_context)
                )
            except SnapshotUnavailable as exc:
                self._fail(exc.reason)
            except Exception:
                self._fail("snapshot_query_failed")
            if monotonic() - now > 45:
                self._fail("monitor_delayed")
            if observed is None:
                self._fail("snapshot_unavailable")
            if observed != self.expected:
                self._fail("network_changed")
            self._generation += 1
            if not monitor:
                self._binding_generation += 1
