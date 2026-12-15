from types import SimpleNamespace

import pytest
from app.launcher import LauncherWindow
from app.launcher_tray import NativeTray


def launcher(*, repeated=False, actions=(), opener=lambda url: True):
    events = []
    widget = SimpleNamespace(
        state=lambda value: None,
        configure=lambda **kwargs: None,
        grid=lambda: None,
        grid_remove=lambda: None,
        start=lambda value: None,
        stop=lambda: None,
    )
    window = LauncherWindow.__new__(LauncherWindow)
    window.root = SimpleNamespace(
        deiconify=lambda: events.append("shown"),
        lift=lambda: events.append("raised"),
        destroy=lambda: events.append("destroyed"),
        after=lambda *args: None,
    )
    window.backend = SimpleNamespace(
        phase="ready",
        message="Ready",
        url="http://127.0.0.1:8765/",
        alive=lambda: True,
    )
    window.control = SimpleNamespace(poll=lambda: repeated)
    window.tray = SimpleNamespace(poll=lambda: list(actions), close_label="Close NetGuard")
    window.background = True
    window.opened = True
    window.auto_open = True
    window.closing = False
    window.last_phase = "ready"
    window.status = SimpleNamespace(set=lambda message: events.append(message))
    window.progress = window.open_button = window.retry_button = window.close_button = widget
    window.opener = opener
    return window, events


def test_repeated_background_open_reopens_browser_without_showing_window():
    opened = []
    window, events = launcher(repeated=True, opener=lambda url: opened.append(url))
    window.poll()
    assert opened == [window.backend.url]
    assert events == []


def test_diagnostic_window_remains_available_on_repeat_open():
    window, events = launcher(repeated=True)
    window.background = False
    window.poll()
    assert events == ["shown", "raised"]


@pytest.mark.parametrize("phase", ["error", "stopped"])
def test_background_startup_failure_or_unexpected_stop_exposes_controls(phase):
    window, events = launcher()
    window.backend.phase = phase
    window.poll()
    assert "shown" in events and "raised" in events


def test_failed_browser_open_exposes_recovery_controls():
    window, events = launcher(opener=lambda url: False)
    window.open()
    assert events[:2] == ["shown", "raised"]
    assert "browser could not open" in events[-1]


def test_notification_menu_routes_actions_through_gui_poll():
    window, events = launcher(actions=["open", "help", "close"])
    window.open = lambda: events.append("browser")
    window.help = lambda: events.append("help")
    window.close = lambda: events.append("close")
    window.poll()
    assert events == ["browser", "help", "close"]


def test_external_backend_menu_only_closes_launcher():
    window, events = launcher()
    window.backend.phase = "external"
    window.poll()
    assert window.tray.close_label == "Close launcher"
    assert "shown" not in events


def test_open_requested_during_startup_opens_when_ready():
    opened = []
    window, events = launcher(opener=lambda url: opened.append(url))
    window.backend.url = None
    window.auto_open = False
    window.open()
    assert opened == []
    window.backend.url = "http://127.0.0.1:8765/"
    window.poll()
    assert opened == [window.backend.url]
    assert "shown" not in events


def test_notification_keyboard_and_double_click_actions_are_queued():
    tray = NativeTray.__new__(NativeTray)
    tray.actions = []
    for detail in [0x203, 0x401, (1 << 16) | 0x401]:
        assert tray._message(1, 0x8001, 0, detail) == 0
    assert tray.poll() == ["open", "open", "open"]
    assert tray.poll() == []


def test_notification_menu_supports_mouse_and_keyboard():
    tray = NativeTray.__new__(NativeTray)
    calls = []
    tray._menu = lambda window: calls.append(window)
    for detail in [0x205, (1 << 16) | 0x7B]:
        assert tray._message(9, 0x8001, 0, detail) == 0
    assert calls == [9, 9]
