"""Study preparation must preserve facts and never fabricate AI or lab results."""

import csv
import json

import pytest
from scripts.check_lab_report import Expectations, compare
from scripts.prepare_evaluation import entries, factual_hash, page, prepare, scenario


@pytest.mark.asyncio
async def test_offline_kit_is_blinded_uses_identical_facts_and_has_no_fake_ai(tmp_path):
    output = tmp_path / "kit"
    manifest = await prepare(output)
    assert manifest["synthetic_only"] and not manifest["reader_results_collected"]
    assert len(manifest["cases"]) == 5
    for case in manifest["cases"]:
        assert not case["views"]["ollama_selected"]["available"]
        a, b = (case["views"][name] for name in ("original", "reviewed_fixed"))
        assert a["facts_sha256"] == b["facts_sha256"] == case["facts_sha256"]
        for view in (a, b):
            text = (output / view["file"]).read_text(encoding="utf-8")
            assert "No real devices were scanned" in text
            assert "<script" not in text and "http://" not in text
            assert "192.168.56.10" not in text
            assert "ollama_selected" not in text and "reviewed_fixed" not in text
    with (output / "reader-results.csv").open() as handle:
        assert len(list(csv.reader(handle))) == 1
    with pytest.raises(FileExistsError):
        await prepare(output)


def test_study_views_escape_text_and_distinguish_zero_assessment_from_zero_findings():
    document = scenario("http")
    before = factual_hash(document)
    wording = entries(document, "original")
    wording[0] = ("<script>unsafe</script>", wording[0][1], wording[0][2])
    html = page(document, wording)
    assert "&lt;script&gt;unsafe&lt;/script&gt;" in html and "<script>unsafe" not in html
    assert factual_hash(document) == before
    assert scenario("zero_findings").coverage.service_completed_count == 1
    assert scenario("no_responders").coverage.service_completed_count == 0
    assert scenario("incomplete").unfinished_device_count == 1


def expectations():
    return Expectations(
        profile="light",
        ground_truth_evidence="Independently reviewed lab service configuration",
        checks=[
            {
                "check_id": "http",
                "address": "192.168.56.10",
                "port": 80,
                "state": "open",
                "service": "http",
                "rules": ["R03"],
            }
        ],
    )


def test_lab_checker_does_not_turn_guessed_names_or_unfinished_checks_into_passes():
    expected = expectations()
    document = scenario("http")
    result = compare(document, expected)
    assert result["observations_match"] and result["synthetic"]
    document.services[0].detection_method = "table"
    assert compare(document, expected)["checks"][0]["status"] == "FAIL"
    document = scenario("incomplete")
    document.coverage.targets[0].service_status = "timed_out"
    result = compare(document, expected)
    assert not result["observations_match"]
    assert result["checks"][0]["status"] == "NOT_ASSESSED"
    document = scenario("http")
    document.services.clear()
    assert compare(document, expected)["checks"][0]["status"] == "NOT_ASSESSED"


def test_lab_checker_rejects_unchanged_template_and_wrong_profile():
    expected = expectations()
    expected.profile = "deep-tcp-v1"
    with pytest.raises(ValueError, match="profile"):
        compare(scenario("http"), expected)
    expected = expectations()
    expected.ground_truth_evidence = "TEMPLATE ONLY: replace before evaluation"
    with pytest.raises(ValueError, match="ground-truth"):
        compare(scenario("http"), expected)


def test_recorded_synthetic_evidence_is_not_claimed_as_real_ai():
    from app.schemas.scan import ExplanationRecord
    from scripts.prepare_evaluation import record_eligible

    record = ExplanationRecord(
        finding_id="fixture",
        status="ready",
        source="ai",
        provider="synthetic-reviewed",
        model="fixture",
        prompt_version="4.4.1",
    )
    assert not record_eligible(record)
    assert not record_eligible(None)
    with pytest.raises(ValueError, match="Actual validated"):
        entries(scenario("http"), "ollama_selected")


def test_template_contains_no_test_outcomes():
    from pathlib import Path

    template = Path("docs/evaluation/templates/lab-expectations-template.json")
    expected = json.loads(template.read_text())
    assert expected["ground_truth_evidence"].startswith("TEMPLATE")
