"""Report-linked contracts: readable scope failures and a retained HTTP observation.

The HTTP port element is historical evidence; its enclosing host and completion
context are explicitly synthetic. No scanner, model or public lookup is started.
"""

from pathlib import Path
from uuid import uuid4
from xml.etree import ElementTree

import pytest
from app.main import create_app
from app.risk.engine import evaluate_device
from app.scanner.parser import parse_host
from app.security.session import SessionManager
from fastapi.testclient import TestClient
from tests.session_helpers import BASE_URL, authenticate_client


@pytest.mark.parametrize("endpoint", ["/api/live-scans", "/api/scans"])
@pytest.mark.parametrize("profile", ["light", "deep-tcp-v1"])
def test_a01_connection_mismatch_is_readable_and_creates_no_job(monkeypatch, endpoint, profile):
    monkeypatch.setenv("APP_ALLOWED_NETWORK", "192.168.56.0/24")
    monkeypatch.setattr("app.api.scans.detect_private_network", lambda: "192.168.57.0/24")
    monkeypatch.setattr("app.api.scans.nmap_preflight", lambda config: (True, "synthetic"))
    monkeypatch.setattr("app.api.scans.resolve_nmap_path", lambda config: "synthetic-nmap")
    manager = SessionManager()
    with TestClient(create_app(session_manager=manager), base_url=BASE_URL) as client:
        headers = authenticate_client(client, manager)
        response = client.post(
            endpoint,
            json={
                "mode": "known_hosts",
                "hosts": ["192.168.56.10"],
                "profile": profile,
                "authorised": True,
            },
            headers=headers,
        )
        assert response.status_code == 409
        explanation = response.json()["detail"]
        assert isinstance(explanation, str), "The browser needs a readable error, not raw values"
        assert "Settings" in explanation and "range" in explanation
        assert client.get("/api/scans").json()["total"] == 0
        assert not client.app.state.supervisor.active_scan_ids


def http_document():
    port = ElementTree.fromstring(
        (Path(__file__).parent / "fixtures" / "retained-http-port.xml").read_text(encoding="utf-8")
    )
    root = ElementTree.Element("nmaprun")
    host = ElementTree.SubElement(root, "host")
    ElementTree.SubElement(host, "status", state="up")
    ElementTree.SubElement(host, "address", addr="192.168.56.10", addrtype="ipv4")
    ElementTree.SubElement(host, "ports").append(port)
    stats = ElementTree.SubElement(root, "runstats")
    ElementTree.SubElement(stats, "finished", exit="success")
    return root, port


@pytest.mark.parametrize("variant", ["retained", "low_confidence", "ambiguous", "table", "tls"])
def test_a02_retained_http_observation_and_negative_rule_boundaries(variant):
    root, port = http_document()
    if variant == "low_confidence":
        port.find("service").set("conf", "6")
    elif variant == "ambiguous":
        port.find("state").set("state", "open|filtered")
    elif variant == "table":
        port.find("service").set("method", "table")
    elif variant == "tls":
        port.find("service").set("tunnel", "ssl")
    device, services = parse_host(
        ElementTree.tostring(root),
        "192.168.56.10",
        str(uuid4()),
        profile_tcp_ports=[80],
        profile_udp_ports=[],
        fill_unknown=False,
    )
    assert len(services) == 1
    service = services[0]
    assert service.port == 80 and service.name == "http"
    findings = evaluate_device(device, services, profile="light")
    if variant == "retained":
        assert service.nmap_confidence == 10 and service.detection_method == "probed"
        assert service.product == "lighttpd" and service.version == "1.4.67"
        assert [(item.rule_id, item.severity) for item in findings] == [("R03", "low")]
        assert findings[0].service_id == service.service_id
        assert findings[0].device_id == device.device_id
    else:
        assert not findings, (
            "Uncertain or protected observations must not become plain HTTP findings"
        )


def test_a02_unexpected_host_rejects_the_retained_port_before_assessment():
    root, _ = http_document()
    with pytest.raises(ValueError, match="unexpected target"):
        parse_host(
            ElementTree.tostring(root),
            "192.168.56.11",
            str(uuid4()),
            profile_tcp_ports=[80],
            profile_udp_ports=[],
            fill_unknown=False,
        )
