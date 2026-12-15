from pathlib import Path
from uuid import UUID

import pytest
from app.schemas.scan import DeviceComparison
from app.storage.comparisons import saved_comparison_view
from app.storage.json_store import JsonStore
from tests.unit.test_structured_comparisons import report


def save(store, document):
    return store._write_scan(document)


def snapshots(root):
    return {path: path.read_bytes() for path in Path(root).rglob("*.json")}


@pytest.mark.asyncio
async def test_legacy_comparison_uses_earlier_saved_facts_without_rewriting_any_json(tmp_path):
    store = JsonStore(tmp_path)
    previous, current = report(13, [80]), report(14, [443])
    previous.devices[0].hostname = "Historical name"
    previous.devices[0].hostname_source = "nmap"
    save(store, previous)
    save(store, current)
    before = snapshots(tmp_path)
    evidence = current.model_dump(mode="json")

    values = await saved_comparison_view(store, current)

    value = values[current.devices[0].device_id]
    assert value.status == "available"
    assert value.source_scan_id == UUID(previous.scan_id)
    assert value.source_created_at == previous.created_at
    assert [item.port for item in value.added] == [443]
    assert [item.port for item in value.not_observed] == [80]
    assert current.model_dump(mode="json") == evidence
    assert snapshots(tmp_path) == before


@pytest.mark.asyncio
async def test_opening_an_older_report_ignores_even_a_large_newer_history(tmp_path):
    store = JsonStore(tmp_path)
    previous, current = report(13, [80]), report(14, [443])
    save(store, previous)
    save(store, current)
    for _ in range(55):
        future = report(15, [22])
        save(store, future)

    values = await saved_comparison_view(store, current)

    value = values[current.devices[0].device_id]
    assert value.status == "available"
    assert value.source_scan_id == UUID(previous.scan_id)
    assert [item.port for item in value.not_observed] == [80]


@pytest.mark.asyncio
async def test_unreadable_candidate_does_not_hide_another_earlier_report(tmp_path):
    store = JsonStore(tmp_path)
    previous, current, broken = report(12, [80]), report(14, [443]), report(13, [22])
    save(store, previous)
    save(store, current)
    save(store, broken)
    (tmp_path / "scans" / broken.scan_id / "scan.json").write_text("broken", encoding="utf-8")

    values = await saved_comparison_view(store, current)

    assert values[current.devices[0].device_id].source_scan_id == UUID(previous.scan_id)


@pytest.mark.asyncio
async def test_existing_comparisons_and_running_reports_do_not_load_more_history():
    class NoHistory:
        async def list_scans(self, **kwargs):
            pytest.fail("This report should not read comparison history")

    current = report(14, [])
    current.phase = "analysis"
    assert await saved_comparison_view(NoHistory(), current) == {}
    current.phase = "finished"
    current.devices[0].comparison = DeviceComparison(
        current_created_at=current.created_at, reason="Saved comparison"
    )
    assert await saved_comparison_view(NoHistory(), current) == {}


@pytest.mark.asyncio
async def test_unavailable_history_returns_a_specific_retryable_explanation():
    class UnavailableHistory:
        async def list_scans(self, **kwargs):
            raise PermissionError("Synthetic unavailable history")

    current = report(14, [])
    values = await saved_comparison_view(UnavailableHistory(), current)
    value = values[current.devices[0].device_id]
    assert value.status == "not_compared"
    assert "Reload this report" in value.reason
    assert value.source_scan_id is None


@pytest.mark.asyncio
@pytest.mark.parametrize("difference", ["mac", "network", "profile", "unfinished"])
async def test_legacy_view_keeps_identity_scope_profile_and_completion_guards(tmp_path, difference):
    store = JsonStore(tmp_path)
    previous, current = report(13, [80]), report(14, [443])
    if difference == "mac":
        current.devices[0].mac = None
    elif difference == "network":
        previous.policy["allowed_network"] = "192.168.57.0/24"
    elif difference == "profile":
        previous.policy["profile_id"] = "another-profile"
    else:
        previous.coverage.targets[0].service_status = "timed_out"
    save(store, previous)
    save(store, current)

    values = await saved_comparison_view(store, current)

    assert values[current.devices[0].device_id].status == "not_compared"


@pytest.mark.asyncio
async def test_history_cutoff_compares_instants_instead_of_date_strings(tmp_path):
    store = JsonStore(tmp_path)
    previous, future, current = report(13, []), report(12, []), report(14, [])
    current.created_at = "2026-10-14T00:00:00Z"
    previous.created_at = "2026-10-14T01:00:00+04:00"
    future.created_at = "2026-10-13T22:00:00-04:00"
    for document in (previous, future, current):
        save(store, document)

    page = await store.list_scans(source="live", offset=0, limit=50, before=current.created_at)

    assert [item["scan_id"] for item in page["items"]] == [previous.scan_id]
    assert page["total"] == 1


def test_saved_report_api_rebuilds_only_comparison_fields(tmp_path, monkeypatch):
    from app.main import create_app
    from app.security.session import SessionManager
    from fastapi.testclient import TestClient
    from tests.session_helpers import BASE_URL, authenticate_client

    monkeypatch.setenv("APP_DATA_DIR", str(tmp_path))
    manager = SessionManager()
    app = create_app(session_manager=manager)
    previous, current = report(13, [80]), report(14, [443])
    with TestClient(app, base_url=BASE_URL) as client:
        authenticate_client(client, manager)
        save(app.state.store, previous)
        save(app.state.store, current)
        before = snapshots(tmp_path)
        response = client.get(f"/api/live-scans/{current.scan_id}")
        assert response.status_code == 200
        payload = response.json()
        assert payload["devices"][0]["comparison"]["status"] == "available"
        assert payload["devices"][0]["comparison"]["source_scan_id"] == previous.scan_id
        payload["devices"][0]["comparison"] = None
        assert payload["devices"] == current.model_dump(mode="json")["devices"]
        for service in payload["services"]:
            service.pop("cve_lookup_available")
        for field in ("services", "findings", "coverage", "target", "policy", "revision"):
            assert payload[field] == current.model_dump(mode="json")[field]
        assert snapshots(tmp_path) == before
