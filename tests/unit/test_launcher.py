import asyncio
import json
import os
import socket
import threading
import time
from pathlib import Path
from types import SimpleNamespace
from uuid import uuid4

import pytest
import uvicorn
from app.launcher_control import LauncherControl
from app.launcher_runtime import DesktopBackend, logging_config
from filelock import FileLock


def wait_for(check):
    deadline = time.monotonic() + 3
    while time.monotonic() < deadline:
        if check():
            return
        time.sleep(0.01)
    raise AssertionError("Launcher did not reach the expected state")


def test_repeated_launch_forwards_only_an_open_request_and_never_a_session(tmp_path):
    primary, second = LauncherControl(tmp_path), LauncherControl(tmp_path)
    assert primary.acquire()
    assert not second.acquire()
    accepted = []
    worker = threading.Thread(target=lambda: accepted.append(second.forward(timeout=2)))
    worker.start()
    try:
        wait_for(primary.poll)
        worker.join(2)
        assert accepted == [True]
        assert primary.poll() is False
        files = " ".join(path.read_text() for path in tmp_path.glob("*.json"))
        assert "token" not in files and "http" not in files and "session" not in files
        assert set(json.loads(primary.info.read_text())) == {"version", "run_id", "last_request"}
    finally:
        primary.close()
        worker.join(2)
    replacement = LauncherControl(tmp_path)
    assert replacement.acquire()
    replacement.close()


@pytest.mark.parametrize("mode", ["wrong_owner", "wrong_action", "invalid_id", "oversized"])
def test_control_ignores_untrusted_or_unrelated_requests(tmp_path, mode):
    control = LauncherControl(tmp_path)
    assert control.acquire()
    try:
        message = {
            "version": 1,
            "run_id": control.run_id,
            "request_id": str(uuid4()),
            "action": "open",
        }
        if mode == "wrong_owner":
            message["run_id"] = str(uuid4())
        elif mode == "wrong_action":
            message["action"] = "stop"
        elif mode == "invalid_id":
            message["request_id"] = "not-a-request-id"
        else:
            message["extra"] = "x" * 2000
        control.request.write_text(json.dumps(message), encoding="utf-8")
        assert control.poll() is False
        assert control.last_request is None
    finally:
        control.close()


def test_control_does_not_follow_message_symlinks(tmp_path):
    control = LauncherControl(tmp_path)
    assert control.acquire()
    target = tmp_path / "protected.json"
    target.write_text('{"version":1}', encoding="utf-8")
    try:
        try:
            control.request.symlink_to(target)
        except OSError:
            pytest.skip("Creating symlinks requires platform permission")
        assert control.poll() is False
        with pytest.raises(ValueError, match="path"):
            control.write(control.request, {"version": 1})
        assert target.read_text() == '{"version":1}'
    finally:
        control.close()


def test_control_timeout_does_not_claim_the_existing_launcher_opened(tmp_path):
    control = LauncherControl(tmp_path)
    assert control.forward(timeout=0.01) is False


@pytest.fixture
def fake_server(monkeypatch):
    ready = threading.Event()
    observations = []

    def config(app, **kwargs):
        return SimpleNamespace(app=app, **kwargs)

    async def startup(server, sockets=None):
        observations.append(sockets[0].getsockname())
        server.started = True

    def run(server, sockets=None):
        asyncio.run(server.startup(sockets))
        ready.set()
        while not server.should_exit:
            time.sleep(0.005)

    monkeypatch.setattr(uvicorn, "Config", config)
    monkeypatch.setattr(uvicorn.Server, "startup", startup)
    monkeypatch.setattr(uvicorn.Server, "run", run)
    return ready, observations


def backend(tmp_path, **kwargs):
    return DesktopBackend(SimpleNamespace(data_dir=tmp_path, port=0), **kwargs)


def test_owned_backend_reserves_loopback_then_creates_session_and_stops(tmp_path, fake_server):
    ready, observations = fake_server
    created = []
    environment_port = os.getenv("APP_PORT")
    runtime = backend(tmp_path, app_factory=lambda **kwargs: created.append(kwargs) or object())
    runtime.start()
    try:
        assert ready.wait(3)
        assert runtime.phase == "ready" and runtime.owned
        assert len(created) == 1 and observations[0][0] == "127.0.0.1"
        assert created[0]["config"].port == observations[0][1]
        assert os.getenv("APP_PORT") == environment_port
        assert runtime.url.startswith(f"http://127.0.0.1:{observations[0][1]}/#token=")
        assert runtime.server.config.access_log is False
        original = runtime.thread
        runtime.start()
        assert runtime.thread is original and len(created) == 1
    finally:
        runtime.stop()
        runtime.thread.join(3)
    assert not runtime.alive() and runtime.phase == "stopped"


def test_busy_port_uses_another_loopback_port_without_replacing_its_owner(tmp_path, fake_server):
    ready, observations = fake_server
    with socket.socket() as occupied:
        occupied.bind(("127.0.0.1", 0))
        occupied.listen()
        original = occupied.getsockname()
        runtime = backend(tmp_path, app_factory=lambda **kwargs: object())
        runtime.config.port = original[1]
        runtime.start()
        try:
            assert ready.wait(3)
            assert observations[0][0] == "127.0.0.1"
            assert observations[0][1] != original[1]
            assert occupied.getsockname() == original
        finally:
            runtime.stop()
            runtime.thread.join(3)


def test_existing_terminal_backend_is_preserved_and_gets_no_new_session(tmp_path, monkeypatch):
    called = []
    runtime = backend(tmp_path, app_factory=lambda **kwargs: called.append(kwargs))
    runtime.config.port = 8765
    monkeypatch.setattr("app.launcher_runtime.is_netguard", lambda port: True)
    with FileLock(str(tmp_path / "app-instance.lock")):
        runtime.start()
        runtime.thread.join(3)
    assert runtime.phase == "external" and not runtime.owned
    assert runtime.url == "http://127.0.0.1:8765/"
    assert called == [] and runtime.server is None
    runtime.stop()
    assert runtime.phase == "external"


def test_busy_store_at_unknown_port_has_a_friendly_error_and_keeps_reports(tmp_path, monkeypatch):
    source = tmp_path / "saved.json"
    source.write_bytes(b"original saved data")
    monkeypatch.setattr("app.launcher_runtime.is_netguard", lambda port: False)
    runtime = backend(tmp_path)
    with FileLock(str(tmp_path / "app-instance.lock")):
        runtime.start()
        runtime.thread.join(3)
    assert runtime.phase == "error" and runtime.url is None
    assert "another instance" in runtime.message
    assert source.read_bytes() == b"original saved data"


@pytest.mark.parametrize("error", [ImportError("missing"), RuntimeError("private detail")])
def test_startup_failure_never_exposes_a_session_or_private_trace(tmp_path, fake_server, error):
    def fail(**kwargs):
        raise error

    runtime = backend(tmp_path, app_factory=fail)
    runtime.start()
    runtime.thread.join(3)
    assert runtime.phase == "error" and runtime.url is None
    assert "private detail" not in runtime.message
    assert "token=" not in runtime.message


def test_logging_has_no_console_or_access_urls_and_is_bounded(tmp_path):
    config = logging_config(tmp_path / "launcher.log")
    handler = config["handlers"]["local"]
    assert handler["class"].endswith("RotatingFileHandler")
    assert handler["maxBytes"] == 1024 * 1024 and handler["backupCount"] == 1
    assert "stream" not in handler
    assert config["loggers"]["uvicorn.access"]["handlers"] == []


def test_cli_can_open_the_same_desktop_launcher(monkeypatch):
    from app.cli import main

    calls = []
    monkeypatch.setattr("app.launcher.main", lambda args: calls.append(args) or 0)
    assert main(["launch"]) == 0
    assert main(["launch", "--no-browser"]) == 0
    assert main(["launch", "--window"]) == 0
    assert calls == [[], ["--no-browser"], ["--window"]]


def test_package_exposes_a_gui_entry_point():
    import tomllib

    root = Path(__file__).resolve().parents[2]
    metadata = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))
    assert metadata["project"]["gui-scripts"]["netguard"] == "app.launcher:main"


def test_explicit_launcher_config_uses_the_matching_request_boundary(tmp_path):
    from app.config import AppConfig
    from app.main import create_app
    from app.security.session import SessionManager
    from fastapi.testclient import TestClient

    manager = SessionManager()
    config = AppConfig(data_dir=tmp_path / "launcher-data", port=8923, ai_provider="none")
    app = create_app(session_manager=manager, config=config)
    original_port = os.getenv("APP_PORT")
    base = "http://127.0.0.1:8923"
    with TestClient(app, base_url=base) as client:
        response = client.post(
            "/api/session", json={"token": manager.bootstrap_token}, headers={"Origin": base}
        )
        assert response.status_code == 200
        assert client.get("/api/reports").status_code == 200
        assert client.get("/api/reports", headers={"Host": "127.0.0.1:8765"}).status_code == 403
        assert app.state.store.data_root == config.data_dir
    assert os.getenv("APP_PORT") == original_port
