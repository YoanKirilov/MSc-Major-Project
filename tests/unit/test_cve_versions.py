"""Synthetic applicability boundaries and beginner actions; no live requests."""

from copy import deepcopy

import httpx
import pytest
from app.explanations.cve import PROMPT_VERSION, explain_cves
from app.scanner.cve import NvdClient
from app.scanner.cve_versions import assess_versions
from app.schemas.cve import CveLookup, CveReference
from tests.unit.test_cves import CveProvider

PRODUCT = "cpe:2.3:a:lighttpd:lighttpd:*:*:*:*:*:*:*:*"
QUERY = PRODUCT.replace("lighttpd:*:", "lighttpd:1.4.67:")


def record(**changes):
    return {
        "configurations": [
            {
                "nodes": [
                    {
                        "operator": "OR",
                        "cpeMatch": [{"vulnerable": True, "criteria": PRODUCT, **changes}],
                    }
                ]
            }
        ]
    }


@pytest.mark.parametrize(
    "bounds,status",
    [
        (
            {"versionStartIncluding": "1.4.56", "versionEndExcluding": "1.4.67"},
            "different_versions",
        ),
        (
            {"versionStartIncluding": "1.4.80", "versionEndExcluding": "1.4.81"},
            "different_versions",
        ),
        ({"versionStartIncluding": "1.4.56", "versionEndIncluding": "1.4.67"}, "possible_match"),
        ({"versionStartExcluding": "1.4.67"}, "different_versions"),
        ({"versionStartIncluding": "1.4.9"}, "possible_match"),
        ({"versionEndIncluding": "1.4.67.0"}, "possible_match"),
        ({"versionEndIncluding": "1.4.66"}, "different_versions"),
        ({"criteria": QUERY}, "possible_match"),
        ({"criteria": QUERY.replace("1.4.67", "1.4.65")}, "different_versions"),
        ({"criteria": "cpe:/a:lighttpd:lighttpd:1.4.65"}, "different_versions"),
        ({"versionStartIncluding": "1.4.80", "versionEndIncluding": "1.4.60"}, "unknown"),
        ({"versionStartIncluding": "1.4.67", "versionStartExcluding": "1.4.66"}, "unknown"),
        ({"versionStartIncluding": "1.4.67", "versionEndExcluding": "1.4.67"}, "unknown"),
        ({"versionEndIncluding": "1.4.67-ubuntu1"}, "unknown"),
        ({"versionEndIncluding": "1.04.67"}, "unknown"),
        ({"versionEndIncluding": True}, "unknown"),
        ({"versionEndIncluding": None}, "unknown"),
        ({"criteria": QUERY, "versionStartIncluding": "1.4.80"}, "unknown"),
        ({}, "unknown"),
    ],
)
def test_version_comparisons_use_explicit_numeric_bounds(bounds, status):
    result = assess_versions(record(**bounds), QUERY)
    assert result.status == status
    assert result.recorded_version == "1.4.67"
    if status != "unknown":
        assert result.evidence


@pytest.mark.parametrize("query", [None, PRODUCT, QUERY.replace("1.4.67", "1.4.67-ubuntu1")])
def test_absent_or_non_numeric_recorded_versions_remain_unknown(query):
    assert assess_versions(record(versionEndExcluding="1.4.67"), query).status == "unknown"


@pytest.mark.parametrize(
    "change", ["and", "negated", "invalid", "empty_branch", "too_many", "qualified"]
)
def test_incomplete_or_conditional_evidence_cannot_exclude_a_device(change):
    data = record(versionEndExcluding="1.4.67")
    node = data["configurations"][0]["nodes"][0]
    if change == "and":
        data["configurations"][0]["operator"] = "AND"
    elif change == "negated":
        node["negate"] = True
    elif change == "invalid":
        node["cpeMatch"].append({"vulnerable": "true", "criteria": PRODUCT})
    elif change == "empty_branch":
        data["configurations"].append({})
    elif change == "too_many":
        data["configurations"] += [{} for _ in range(201)]
    else:
        node["cpeMatch"][0]["criteria"] = PRODUCT.replace(
            "*:*:*:*:*:*:*:*", "*:special:*:*:*:*:*:*"
        )
    assert assess_versions(data, QUERY).status == "unknown"


def test_one_matching_or_range_is_retained_but_exclusion_needs_all_ranges():
    data = record(versionEndExcluding="1.4.67")
    matching = record(versionStartIncluding="1.4.67")["configurations"][0]
    data["configurations"].append(matching)
    assert assess_versions(data, QUERY).status == "possible_match"
    data["configurations"][1]["nodes"][0]["cpeMatch"][0]["versionStartIncluding"] = "custom"
    assert assess_versions(data, QUERY).status == "unknown"


@pytest.mark.asyncio
async def test_related_references_rank_usable_version_evidence_before_newer_background():
    rows = []
    for index in range(7):
        data = record(versionEndExcluding="1.4.67")
        data.update(
            id=f"CVE-2025-{10000 + index}",
            published=f"2025-01-{index + 1:02}T00:00:00",
            descriptions=[{"lang": "en", "value": "Synthetic case"}],
        )
        rows.append({"cve": data})
    rows[0]["cve"] = {
        **record(versionStartIncluding="1.4.67"),
        **{key: value for key, value in rows[0]["cve"].items() if key != "configurations"},
    }
    client = NvdClient(
        httpx.MockTransport(
            lambda _: httpx.Response(200, json={"totalResults": 7, "vulnerabilities": rows})
        )
    )
    result = CveLookup(
        service_id="test",
        checked_at="2026-10-29T00:00:00Z",
        query=QUERY,
        status="no_matches",
        message="test",
    )
    await client._related_lookup(result, PRODUCT)
    assert result.related_results[0].cve_id == "CVE-2025-10000"
    assert result.related_results[0].version_assessment.status == "possible_match"
    assert len(result.related_results) == 5 and result.related_truncated
    assert result.related_selection == "relevance_first"


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "status", ["no_matches", "unavailable", "identity_unresolved", "insufficient_evidence"]
)
async def test_no_reference_guidance_never_tells_a_reader_to_follow_a_missing_link(status):
    lookup = CveLookup(
        service_id="test", checked_at="2026-10-29T00:00:00Z", status=status, message="Saved outcome"
    )
    result = await explain_cves(lookup, None)
    assert result.guidance and result.ai_prompt_version == PROMPT_VERSION
    text = " ".join(result.explanation)
    assert "CVE link" not in text and "reference numbers below" not in text
    assert "model" in text and "unsure" in text
    assert "compare the affected versions" not in text


@pytest.mark.asyncio
async def test_model_cannot_invent_actions_or_change_reference_comparisons():
    lookup = CveLookup(
        service_id="test",
        checked_at="2026-10-29T00:00:00Z",
        status="candidates",
        message="test",
        results=[
            CveReference(
                cve_id="CVE-2025-10000",
                description="test",
                version_assessment=assess_versions(record(versionEndExcluding="1.4.67"), QUERY),
            )
        ],
    )
    original = deepcopy(lookup.results)
    provider = CveProvider()
    result = await explain_cves(lookup, provider)
    assert result.ai_source == "ollama" and result.results == original
    provider.invent = True
    result = await explain_cves(result, provider)
    assert result.ai_source == "fixed" and result.results == original
    assert "CVE-9999" not in " ".join(result.explanation)
