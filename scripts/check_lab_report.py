"""Compare saved observations with independent lab expectations; never start a scan."""

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Literal

from pydantic import Field, IPvAnyAddress

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from app.schemas.common import StrictModel  # noqa: E402
from app.schemas.scan import ScanDocument  # noqa: E402


class ExpectedCheck(StrictModel):
    check_id: str = Field(min_length=1, max_length=80)
    address: IPvAnyAddress
    protocol: Literal["tcp", "udp"] = "tcp"
    port: int = Field(ge=1, le=65535)
    state: Literal["open", "closed", "filtered"]
    service: str | None = Field(default=None, max_length=80)
    rules: list[str] = Field(default_factory=list, max_length=16)


class Expectations(StrictModel):
    schema_version: Literal[1] = 1
    profile: Literal["light", "deep-tcp-v1"]
    ground_truth_evidence: str = Field(min_length=10, max_length=1000)
    checks: list[ExpectedCheck] = Field(min_length=1, max_length=128)


def compare(document, expected):
    if expected.ground_truth_evidence.startswith("TEMPLATE"):
        raise ValueError("Replace the template with independent lab ground-truth evidence")
    if document.policy.get("profile") != expected.profile:
        raise ValueError("Report profile differs from the independently specified expectations")
    if len({item.check_id for item in expected.checks}) != len(expected.checks):
        raise ValueError("Expectation IDs must be unique")
    rows = []
    for item in expected.checks:
        row = {"check_id": item.check_id, "status": "NOT_ASSESSED"}
        targets = [t for t in document.coverage.targets if t.ip == str(item.address)]
        devices = [d for d in document.devices if d.ip == str(item.address)]
        if len(targets) != 1 or targets[0].service_status != "completed" or len(devices) != 1:
            row["reason"] = "The expected device check did not complete unambiguously."
        else:
            matches = [
                s
                for s in document.services
                if s.device_id == devices[0].device_id
                and s.port == item.port
                and s.protocol == item.protocol
            ]
            if len(matches) != 1:
                row["reason"] = (
                    "No unique per-port evidence; absence or a folded summary is not a pass."
                )
            else:
                service = matches[0]
                rule_ids = sorted(
                    f.rule_id for f in document.findings if f.service_id == service.service_id
                )
                supported_name = (
                    service.detection_method == "probed"
                    and service.nmap_confidence is not None
                    and service.nmap_confidence >= 7
                    and service.name == item.service
                )
                match = (
                    service.state == item.state
                    and (item.service is None or supported_name)
                    and rule_ids == sorted(item.rules)
                )
                row.update(
                    status="PASS" if match else "FAIL",
                    reason="Selected observations match expectations."
                    if match
                    else "Recorded state, probed identity or rule findings differ.",
                    observed_state=service.state,
                    observed_rules=rule_ids,
                )
        rows.append(row)
    complete = document.phase == "finished" and document.state == "completed"
    return {
        "source": document.source,
        "scan_state": document.state,
        "synthetic": document.source != "live" or bool(document.policy.get("synthetic_evaluation")),
        "coverage_complete": complete and document.coverage.service_stage_complete,
        "checks": rows,
        "observations_match": complete
        and document.coverage.service_stage_complete
        and all(row["status"] == "PASS" for row in rows),
        "limitation": (
            "This checks specified observations, not complete device security "
            "or IoT recognition accuracy."
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--report", required=True, type=Path, help="Saved scan.json, not an API response"
    )
    parser.add_argument("--expectations", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    output = args.output.resolve()
    if not output.is_relative_to(ROOT / ".test-artifacts") or output.exists():
        parser.error("Choose a new output file under .test-artifacts")
    if args.report.stat().st_size > 20 * 1024 * 1024 or args.expectations.stat().st_size > 65536:
        parser.error("Input exceeds its bounded size limit")
    raw = args.report.read_bytes()
    document = ScanDocument.model_validate_json(raw)
    expected_raw = args.expectations.read_bytes()
    result = compare(document, Expectations.model_validate_json(expected_raw))
    if result["synthetic"]:
        parser.error("Synthetic examples cannot establish live lab validation")
    result.update(
        report_sha256=hashlib.sha256(raw).hexdigest(),
        expectations_sha256=hashlib.sha256(expected_raw).hexdigest(),
    )
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("x", encoding="utf-8") as handle:
        handle.write(json.dumps(result, indent=2))
    print(
        json.dumps(
            {
                "observations_match": result["observations_match"],
                "coverage_complete": result["coverage_complete"],
                "output": str(output),
            }
        )
    )
    return 0 if result["observations_match"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
