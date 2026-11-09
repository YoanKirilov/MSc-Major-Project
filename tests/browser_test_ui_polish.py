"""Focused polish acceptance using isolated synthetic reports, never live scans."""

import os
from pathlib import Path

import pytest
from tests.browser_test_appearance import _CONTRAST
from tests.browser_test_ui_ux import _open
from tests.browser_test_ui_ux import ui as ui
from tests.fixtures.browser import assert_page_reflows, wait_for_report_ready

pytestmark = [
    pytest.mark.browser,
    pytest.mark.skipif(os.getenv("RUN_BROWSER_TESTS") != "1", reason="Opt-in synthetic browsers"),
]


def display_conditions(page, theme, size, *, spaced=False, forced=False):
    page.emulate_media(forced_colors="active" if forced else "none", reduced_motion="reduce")
    page.evaluate(
        """options => {
            document.documentElement.dataset.theme = options.theme;
            document.documentElement.dataset.textSize = options.size;
            if (options.spaced) {
                for (const element of document.querySelectorAll('*')) {
                    element.style.setProperty('line-height', '1.5', 'important');
                    element.style.setProperty('letter-spacing', '.12em', 'important');
                    element.style.setProperty('word-spacing', '.16em', 'important');
                }
                for (const p of document.querySelectorAll('p'))
                    p.style.setProperty('margin-bottom', '2em', 'important');
            }
        }""",
        {"theme": theme, "size": size, "spaced": spaced},
    )


def capture(page, label):
    destination = os.getenv("NETGUARD_UI_POLISH_DIR")
    if not destination or page.context.browser.browser_type.name != "chromium":
        return
    folder = Path(destination)
    folder.mkdir(parents=True, exist_ok=True)
    page.screenshot(path=folder / f"synthetic-{label}.png", full_page=False)


@pytest.mark.parametrize(
    "width,height,theme,size,spaced,forced",
    [
        (320, 568, "dark", "larger", False, False),
        (390, 844, "light", "larger", False, False),
        (844, 390, "dark", "larger", True, False),
        (1440, 1000, "light", "standard", False, False),
        (320, 568, "dark", "larger", False, True),
    ],
)
def test_export_dialog_reflows_keeps_privacy_and_keyboard_context(
    ui, width, height, theme, size, spaced, forced
):
    from playwright.sync_api import expect

    page, _ = _open(ui, size=(width, height))
    display_conditions(page, theme, size, spaced=spaced, forced=forced)
    trigger = page.get_by_role("button", name="Print or export", exact=True)
    trigger.click()
    dialog = page.locator("#report-export-dialog")
    expect(dialog).to_be_visible()
    expect(page.locator("#report-export-title")).to_be_focused()
    expect(dialog.locator(".report-export-preview")).to_be_visible()
    expect(dialog.get_by_role("button", name="Print or save PDF", exact=True)).to_be_enabled()
    for checkbox in dialog.get_by_role("checkbox").all():
        expect(checkbox).not_to_be_checked()
    assert "192.168.56." not in dialog.inner_text()
    assert_page_reflows(page, f"export {theme} {size} {width}x{height}")
    bounds = dialog.bounding_box()
    assert bounds and bounds["x"] >= 0 and bounds["y"] >= 0
    assert bounds["width"] <= width and bounds["height"] <= height
    for button in dialog.locator(".report-export-actions button:visible").all():
        rect = button.bounding_box()
        assert rect and rect["height"] >= 44 and rect["width"] <= width
    regions = dialog.locator(".report-export-table-wrap")
    assert regions.count() > 0
    for region in regions.all():
        expect(region).to_have_attribute("role", "region")
        expect(region).to_have_attribute("tabindex", "0")
        assert region.get_attribute("aria-label")
        assert region.evaluate("node => node.clientWidth <= node.parentElement.clientWidth + 1")
    if not forced:
        measurements = page.evaluate(
            _CONTRAST,
            [
                ".report-export-controls > p",
                ".report-export-preview p",
                ".report-export-table-wrap th",
            ],
        )
        assert measurements and all(item["ratio"] >= 4.5 for item in measurements), measurements
    first_control = dialog.get_by_role("checkbox").first
    last_region = regions.last
    last_region.focus()
    page.keyboard.press("Tab")
    expect(first_control).to_be_focused()
    expect(first_control).to_be_in_viewport()
    page.keyboard.press("Shift+Tab")
    expect(last_region).to_be_focused()
    expect(last_region).to_be_in_viewport()
    page.locator("#report-export-title").focus()
    page.keyboard.press("Shift+Tab")
    expect(last_region).to_be_focused()
    expect(last_region).to_be_in_viewport()
    page.locator("#report-export-title").focus()
    for key in ["Tab"] * 9 + ["Shift+Tab"] * 9:
        page.keyboard.press(key)
        assert dialog.evaluate("node => node.contains(document.activeElement)")
    page.locator("#report-export-title").focus()
    dialog.evaluate("node => { node.scrollTop = 0; }")
    capture(page, f"export-{theme}-{size}-{width}x{height}-forced-{forced}")
    page.keyboard.press("Escape")
    expect(dialog).not_to_be_visible()
    expect(trigger).to_be_focused()


def test_failed_export_has_explicit_retry_without_changing_privacy(ui):
    from playwright.sync_api import expect

    page, _ = _open(ui, size=(390, 844))
    attempts = []

    def fail_once(route):
        attempts.append(route.request.url)
        if len(attempts) == 1:
            route.fulfill(
                status=503,
                content_type="application/json",
                body='{"detail":"Preview temporarily unavailable"}',
            )
        else:
            route.continue_()

    page.route("**/api/live-scans/*/share?*", fail_once)
    page.get_by_role("button", name="Print or export", exact=True).click()
    dialog = page.locator("#report-export-dialog")
    retry = dialog.get_by_role("button", name="Retry preview", exact=True)
    expect(retry).to_be_visible()
    expect(dialog.get_by_role("button", name="Print or save PDF", exact=True)).to_be_disabled()
    retry.focus()
    page.keyboard.press("Enter")
    expect(dialog.locator(".report-export-preview")).to_be_visible()
    expect(retry).not_to_be_visible()
    assert len(attempts) == 2 and attempts[0] == attempts[1]
    assert dialog.evaluate("node => node.contains(document.activeElement)")
    assert "192.168.56." not in dialog.inner_text()


@pytest.mark.parametrize("theme,width,height", [("dark", 320, 568), ("light", 1440, 1000)])
def test_core_pages_have_no_page_overflow_and_preserve_hidden_feedback(ui, theme, width, height):
    from playwright.sync_api import expect

    page, base, reports = ui
    page.set_viewport_size({"width": width, "height": height})
    routes = [
        ("scan", "/"),
        ("deep", "/deep"),
        ("devices", "/devices"),
        ("history", "/history"),
        ("settings", "/settings"),
        ("report-partial", f"/scans/{reports['rich'].scan_id}"),
        ("report-empty", f"/scans/{reports['empty'].scan_id}"),
        ("report-failed", f"/scans/{reports['failed'].scan_id}"),
    ]
    for label, route in routes:
        page.goto(base + route)
        page.wait_for_load_state("networkidle")
        if route.startswith("/scans/"):
            wait_for_report_ready(page)
        display_conditions(page, theme, "larger")
        assert_page_reflows(page, f"{label} {theme} larger {width}px")
        if label == "history":
            expect(page.locator(".history-feedback-actions")).not_to_be_visible()
        capture(page, f"{label}-{theme}-larger-{width}")
