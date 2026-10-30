"""A fresh OS monitor cannot authorise a probe needing full Nmap binding."""

import asyncio
from copy import deepcopy
from types import SimpleNamespace

import pytest
from app.scanner import network


def context():
    row = {
        "Index": 11,
        "Profile": "Lab",
        "Addresses": [{"IPAddress": "192.168.56.10", "PrefixLength": 24}],
        "Gateways": ["192.168.56.1"],
    }
    return {
        "address": "192.168.56.10",
        "interface": "eth1",
        "connection": row,
        "routed_connections": [row],
    }


def test_monitor_reads_os_facts_without_starting_nmap_and_detects_changes(monkeypatch):
    expected = context()
    rows = [deepcopy(expected["connection"])]
    monkeypatch.setattr(network, "os", SimpleNamespace(name="nt"))
    monkeypatch.setattr(network, "windows_connections", lambda **kw: deepcopy(rows))
    monkeypatch.setattr(
        "app.config.nmap_interface_diagnostic", lambda *a, **k: pytest.fail("No Nmap polling")
    )
    assert network.connection_observation(None, "192.168.56.0/24", "eth1", expected) == expected
    for field, value in [("Profile", "Different"), ("Gateways", ["192.168.56.2"]), ("Index", 12)]:
        rows[0] = deepcopy(expected["connection"])
        rows[0][field] = value
        assert network.connection_observation(None, "192.168.56.0/24", "eth1", expected) != expected
    rows.clear()
    with pytest.raises(network.SnapshotUnavailable):
        network.connection_observation(None, "192.168.56.0/24", "eth1", expected)


@pytest.mark.asyncio
async def test_waiting_probe_cannot_share_a_monitor_only_success():
    started, finish = asyncio.Event(), asyncio.Event()
    calls = []

    async def monitor():
        started.set()
        await finish.wait()
        return {"adapter": 1}

    async def binding():
        calls.append("binding")
        return {"adapter": 2}

    guard = network.NetworkGuard(
        {"adapter": 1}, None, read_async=binding, read_monitor_async=monitor
    )
    pending = asyncio.create_task(guard.monitor())
    await started.wait()
    probe = asyncio.create_task(guard.check())
    await asyncio.sleep(0)
    finish.set()
    await pending
    with pytest.raises(network.NetworkInterrupted, match="network_changed"):
        await probe
    assert calls == ["binding"]


@pytest.mark.asyncio
async def test_monitor_failure_still_latches_and_blocks_next_probe():
    async def failed():
        raise network.SnapshotUnavailable("adapter_query_timeout")

    async def forbidden():
        pytest.fail("No new probe after a monitor failure")

    guard = network.NetworkGuard({}, None, read_async=forbidden, read_monitor_async=failed)
    with pytest.raises(network.NetworkInterrupted, match="adapter_query_timeout"):
        await guard.monitor()
    with pytest.raises(network.NetworkInterrupted, match="adapter_query_timeout"):
        await guard.check()
