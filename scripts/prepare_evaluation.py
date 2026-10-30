"""Prepare blinded synthetic reading conditions; never scan or invent reader results."""

import argparse
import asyncio
import csv
import hashlib
import json
import sys
from html import escape
from pathlib import Path
from uuid import NAMESPACE_URL, uuid4, uuid5

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from app.config import load_config  # noqa: E402
from app.explanations.presentation import plain_finding, plain_report  # noqa: E402
from app.explanations.report import report_input  # noqa: E402
from app.explanations.service import (  # noqa: E402
    PROMPT_VERSION,
    ExplanationService,
    OllamaExplanationProvider,
    build_safe_findings,
)
from app.explanations.validation import validated_line  # noqa: E402
from app.risk.engine import evaluate_device  # noqa: E402
from app.schemas.scan import Device, ScanDocument, Service  # noqa: E402
from app.storage.json_store import JsonStore  # noqa: E402

SCENARIOS = ("telnet", "http", "zero_findings", "no_responders", "incomplete")
CONDITIONS = ("original", "reviewed_fixed", "ollama_selected")
STAMP = "2026-10-29T00:00:00Z"


def identity(value):
    return str(uuid5(NAMESPACE_URL, "netguard-synthetic-evaluation/" + value))


def scenario(name):
    if name not in SCENARIOS:
        raise ValueError("Unknown synthetic scenario")
    scan_id, device_id = identity(name), identity(name + "/device")
    device = Device(
        device_id=device_id,
        scan_id=scan_id,
        ip="192.168.56.10",
        hostname="Example smart device",
        observed_at=STAMP,
    )
    services = []
    if name in {"telnet", "http", "incomplete"}:
        telnet = name == "telnet"
        services = [
            Service(
                service_id=identity(name + "/service"),
                device_id=device_id,
                port=23 if telnet else 80,
                name="telnet" if telnet else "http",
                state="open",
                detection_method="probed",
                nmap_confidence=10,
                observed_at=STAMP,
            )
        ]
    empty, incomplete = name == "no_responders", name == "incomplete"
    target = (
        {"mode": "discover", "cidr": "192.168.56.0/24"}
        if empty
        else {
            "mode": "known_hosts",
            "hosts": ["192.168.56.10"] + (["192.168.56.11"] if incomplete else []),
        }
    )
    targets = [] if empty else [{"ip": device.ip, "service_status": "completed", "attempts": 1}]
    if incomplete:
        targets.append(
            {
                "ip": "192.168.56.11",
                "service_status": "timed_out",
                "reason_code": "host_scan_timeout",
                "attempts": 1,
            }
        )
    return ScanDocument(
        scan_id=scan_id,
        source="demo",
        state="partial" if incomplete else "completed",
        scan_outcome="partial" if incomplete else "completed",
        phase="finished",
        created_at=STAMP,
        finished_at=STAMP,
        target=target,
        policy={"profile": "light", "synthetic_evaluation": True},
        coverage={
            "candidate_count": 1 + int(incomplete),
            "discovered_count": 0,
            "service_attempted_count": 0 if empty else 1 + int(incomplete),
            "service_completed_count": 0 if empty else 1,
            "service_failed_count": int(incomplete),
            "discovery_complete": empty,
            "service_stage_complete": not incomplete,
            "targets": targets,
        },
        devices=[] if empty else [device],
        services=services,
        findings=[] if empty else evaluate_device(device, services),
    )


def factual_hash(document):
    facts = document.model_dump(
        mode="json",
        include={"target", "policy", "coverage", "devices", "services", "findings", "scan_outcome"},
    )
    return hashlib.sha256(json.dumps(facts, sort_keys=True).encode()).hexdigest()


def record_eligible(record):
    return bool(
        record
        and record.provider == "ollama"
        and record.model
        and record.prompt_version == PROMPT_VERSION
        and not record.rejected_fields
        and (record.status == "ready" or record.fallback_reason == "not_simpler")
    )


def checked_model_wording(finding, record, payload):
    encoded = json.dumps([payload], ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    if record.input_hash != hashlib.sha256(encoded.encode()).hexdigest():
        raise ValueError("Model output does not match these source facts")
    title = record.display_title or finding.title
    content = record.content.model_dump()
    limits = (
        record.display_limitations if "limitations" in record.ai_fields else finding.limitations
    )
    originals = {
        "title": finding.title,
        **finding.fixed_explanation.model_dump(),
        "limitations": finding.limitations,
    }
    outputs = {"title": title, **content, "limitations": limits}
    changed = set()
    for field, original in originals.items():
        source = original if isinstance(original, list) else [original]
        candidate = outputs[field] if isinstance(original, list) else [outputs[field]]
        if len(source) != len(candidate):
            raise ValueError("Model output changed the number of source lines")
        for index, (before, after) in enumerate(zip(source, candidate, strict=True)):
            choices = payload["reviewed_choices"][field]
            _, edited = validated_line(
                before,
                after,
                field=field,
                rule_id=finding.rule_id,
                reviewed_choices=choices[index] if isinstance(original, list) else choices,
            )
            if edited:
                changed.add(field)
    if changed != set(record.ai_fields):
        raise ValueError("Changed-field attribution differs from validated wording")
    return title, content, limits


def entries(document, condition):
    if condition not in CONDITIONS:
        raise ValueError("Unknown reading condition")
    overview, overview_payload = report_input(document)
    payloads = {p["finding_id"]: p for p in [overview_payload, *build_safe_findings(document)]}
    records = {record.finding_id: record for record in document.explanations}
    records[overview.finding_id] = document.report_explanation
    result = []
    for finding in [overview, *document.findings]:
        if condition == "reviewed_fixed":
            plain = (
                plain_report(document) if finding.rule_id == "REPORT" else plain_finding(finding)
            )
            result.append(
                (plain.get("title", finding.title), plain["content"], plain["limitations"])
            )
        elif condition == "ollama_selected":
            record = records.get(finding.finding_id)
            if not record_eligible(record):
                raise ValueError(
                    "Actual validated Ollama output unavailable; no AI condition created"
                )
            result.append(checked_model_wording(finding, record, payloads[finding.finding_id]))
        else:
            result.append(
                (finding.title, finding.fixed_explanation.model_dump(), finding.limitations)
            )
    return result


def page(document, wording):
    parts = []
    for title, content, limits in wording:
        section = [f"<section><h2>{escape(title)}</h2>"]
        for key, label in [("meaning", "What was found"), ("why_it_matters", "Why review it")]:
            section.append(f"<h3>{label}</h3><p>{escape(content[key])}</p>")
        for label, lines in [
            ("What remains unknown", limits),
            ("Suggested checks", content["recommended_steps"]),
            ("How to check", content["how_to_check"]),
        ]:
            section.append(
                f"<h3>{label}</h3><ul>"
                + "".join(f"<li>{escape(line)}</li>" for line in lines)
                + "</ul>"
            )
        parts.append("".join(section) + "</section>")
    return (
        "<!doctype html><html lang='en'><meta charset='utf-8'>"
        "<meta name='viewport' content='width=device-width,initial-scale=1'>"
        "<meta http-equiv='Content-Security-Policy' content=\"default-src 'none'; "
        "style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'\">"
        "<title>Example assessment report</title><style>"
        "body{font:1.1rem/1.65 Arial,sans-serif;color:#13232e;background:#fff;"
        "max-width:70ch;margin:auto;padding:1.5rem;overflow-wrap:anywhere}"
        "section{border-top:1px solid #758692;margin-top:2rem}h1,h2,h3{line-height:1.3}"
        "li{margin-block:.6rem}@media print{body{font-size:12pt}}"
        "</style><main><h1>Example assessment report</h1>"
        "<p>This is a fictional example. No real devices were scanned.</p>"
        f"<p>Device checks completed: {document.coverage.service_completed_count}. "
        f"Unfinished: {document.unfinished_device_count}.</p>"
        + "".join(parts)
        + "<p>Please answer the facilitator’s questions. Do not change real device settings.</p>"
        "</main></html>"
    )


async def prepare(output, provider=None):
    output.mkdir(parents=True, exist_ok=False)
    store = JsonStore(output / "synthetic-data")
    manifest = {
        "synthetic_only": True,
        "reader_results_collected": False,
        "prompt_version": PROMPT_VERSION,
        "conditions": list(CONDITIONS),
        "cases": [],
    }
    for name in SCENARIOS:
        document = scenario(name)
        before = factual_hash(document)
        await store.create_scan(document)
        if provider is not None:
            async with asyncio.timeout(180):
                await ExplanationService(store, provider).explain_scan(document.scan_id)
            document = await store.load_scan(document.scan_id)
        if factual_hash(document) != before:
            raise ValueError("Explanation preparation changed the synthetic facts")
        records = [document.report_explanation, *document.explanations]
        case = {
            "scenario": name,
            "facts_sha256": before,
            "views": {},
            "model_records": [r.model_dump(mode="json") for r in records if r],
        }
        for condition in CONDITIONS:
            try:
                wording = entries(document, condition)
            except ValueError as error:
                case["views"][condition] = {"available": False, "reason": str(error)}
                continue
            filename = uuid4().hex + ".html"
            (output / filename).write_text(page(document, wording), encoding="utf-8")
            case["views"][condition] = {"available": True, "file": filename, "facts_sha256": before}
        manifest["cases"].append(case)
    (output / "facilitator-manifest.json").write_text(
        json.dumps(manifest, indent=2), encoding="utf-8"
    )
    with (output / "reader-results.csv").open("w", newline="", encoding="utf-8") as handle:
        csv.writer(handle).writerow(
            [
                "participant_id",
                "scenario",
                "condition",
                "order",
                "facts_sha256",
                "model",
                "prompt_version",
                "unchanged_fields",
                "fallback_fields",
                "q1_score",
                "q2_score",
                "q3_score",
                "q4_score",
                "time_seconds",
                "clarity_1_to_5",
                "reviewer_notes",
            ]
        )
    return manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument(
        "--ollama", action="store_true", help="Actually query the configured local model"
    )
    args = parser.parse_args()
    output = args.output.resolve()
    if not output.is_relative_to(ROOT / ".test-artifacts") or output.exists():
        parser.error("Choose a new directory below .test-artifacts; never overwrite study evidence")
    provider = None
    if args.ollama:
        config = load_config()
        provider = OllamaExplanationProvider(
            model=config.ai_model, base_url=config.ai_base_url, timeout_s=config.ai_timeout_s
        )
        if not asyncio.run(provider.available()):
            parser.error("Local model unavailable; no AI comparison is fabricated")
    manifest = asyncio.run(prepare(output, provider))
    print(
        json.dumps(
            {
                "output": str(output),
                "synthetic_cases": len(manifest["cases"]),
                "ai_views": sum(
                    c["views"]["ollama_selected"]["available"] for c in manifest["cases"]
                ),
                "participant_results": 0,
            }
        )
    )


if __name__ == "__main__":
    main()
