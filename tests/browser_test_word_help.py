"""Exercise reading help without starting scanners, providers or online lookups."""

import os

import pytest
from tests.browser_test_ui_ux import _open
from tests.browser_test_ui_ux import ui as ui
from tests.fixtures.browser import assert_page_reflows

pytestmark = [
    pytest.mark.browser,
    pytest.mark.skipif(os.getenv("RUN_BROWSER_TESTS") != "1", reason="Opt-in word-help browsers"),
]


def example(page):
    page.evaluate(
        """() => {
            const section = document.createElement('section');
            section.id = 'word-help-example';
            const p = document.createElement('p');
            p.textContent = 'IP address, TCP ports and CVE references need review.';
            section.append(p);
            document.querySelector('main').prepend(section);
        }"""
    )
    return page.locator('#word-help-example .word-help[data-word-help="ip"]')


def test_help_supports_keyboard_hover_dismissal_and_dynamic_results(ui):
    from playwright.sync_api import expect

    page, _ = _open(ui)
    term = example(page)
    expect(term).to_be_visible()
    popup = page.locator("#word-definition-ip")
    term.focus()
    expect(popup).to_be_visible()
    expect(term).to_have_attribute("aria-describedby", "word-definition-ip")
    expect(popup).to_contain_text("does not prove which device")
    page.keyboard.press("Escape")
    expect(popup).not_to_be_visible()
    expect(term).to_be_focused()
    page.locator("main").focus()
    expect(page.locator("main")).to_be_focused()
    term.hover()
    expect(popup).to_be_visible()
    popup.hover()
    expect(popup).to_be_visible()
    page.mouse.move(1, 1)
    expect(popup).not_to_be_visible()
    expect(page.locator("#word-help-example p")).to_have_text(
        "IP address, TCP ports and CVE references need review."
    )
    assert page.locator("#word-help-example .word-help .word-help").count() == 0
    page.evaluate("document.querySelector('#word-help-example p').textContent = 'UDP and NVD.'")
    expect(page.locator('#word-help-example [data-word-help="udp"]')).to_be_visible()
    expect(page.locator('#word-help-example [data-word-help="ip"]')).to_have_count(0)
    page.locator('#word-help-example [data-word-help="udp"]').focus()
    expect(page.locator("#word-definition-udp")).to_be_visible()
    page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
    expect(page.locator("#word-definition-udp")).not_to_be_visible()


def test_click_toggle_does_not_submit_and_user_input_links_and_raw_output_stay_intact(ui):
    from playwright.sync_api import expect

    page, _ = _open(ui)
    term = example(page)
    term.click()
    popup = page.locator("#word-definition-ip")
    expect(popup).to_be_visible()
    term.click()
    expect(popup).not_to_be_visible()
    page.evaluate(
        """() => {
            const section = document.querySelector('#word-help-example');
            for (const tag of ['a', 'button', 'label', 'summary', 'code', 'pre', 'textarea']) {
                const node = document.createElement(tag);
                node.dataset.excluded = tag;
                node.textContent = 'TCP and CVE';
                section.append(node);
            }
        }"""
    )
    expect(page.locator("[data-excluded]")).to_have_count(7)
    assert page.locator("[data-excluded] .word-help").count() == 0
    term.focus()
    page.evaluate("document.querySelector('#word-help-example p').replaceChildren()")
    expect(popup).not_to_be_visible()


@pytest.mark.parametrize("theme", ["dark", "light"])
def test_help_fits_narrow_larger_text_and_dismisses_before_its_parent_dialog(ui, theme):
    from playwright.sync_api import expect

    page, _ = _open(ui, size=(320, 568))
    page.evaluate(
        """theme => {
            document.documentElement.dataset.theme = theme;
            document.documentElement.dataset.textSize = 'larger';
            const dialog = document.createElement('dialog');
            dialog.id = 'word-help-modal';
            const p = document.createElement('p'); p.textContent = 'CVE';
            dialog.append(p); document.querySelector('main').append(dialog);
            dialog.showModal();
        }""",
        theme,
    )
    term = page.locator("#word-help-modal .word-help")
    term.focus()
    popup = page.locator("#word-definition-cve")
    expect(popup).to_be_visible()
    expect(popup).to_be_in_viewport(ratio=1)
    assert_page_reflows(page, "word explanation at 320px with larger text")
    page.keyboard.press("Escape")
    expect(popup).not_to_be_visible()
    expect(page.locator("#word-help-modal")).to_be_visible()
    expect(term).to_be_focused()
    page.keyboard.press("Escape")
    expect(page.locator("#word-help-modal")).not_to_be_visible()


def test_real_pages_load_reading_help_and_export_stays_a_plain_report(ui):
    from playwright.sync_api import expect

    page, base, _ = ui
    for route in ["/", "/light", "/deep", "/settings", "/devices", "/history"]:
        page.goto(base + route, wait_until="domcontentloaded")
        expect(page.locator("main")).to_have_attribute("data-word-help-ready", "true")
        expect(page.locator(".word-help-note")).to_be_visible()
    _open(ui)
    page.get_by_role("button", name="Print or export", exact=True).click()
    expect(page.locator(".report-export-preview")).to_be_visible()
    assert page.locator("#report-export-dialog .word-help").count() == 0


def test_touch_opens_and_dismisses_help_without_leaving_the_report(ui):
    from playwright.sync_api import expect

    original, base, report = ui
    context = original.context.browser.new_context(
        has_touch=True, viewport={"width": 390, "height": 844}
    )
    context.add_cookies(original.context.cookies())

    def guard(route):
        if route.request.url.startswith(base + "/") and route.request.method == "GET":
            route.continue_()
        else:
            route.abort()

    context.route("**/*", guard)
    try:
        page = context.new_page()
        page.goto(base + f"/scans/{report['rich'].scan_id}", wait_until="domcontentloaded")
        expect(page.locator("main")).to_have_attribute("data-word-help-ready", "true")
        term = example(page)
        term.tap()
        expect(page.locator("#word-definition-ip")).to_be_visible()
        term.tap()
        expect(page.locator("#word-definition-ip")).not_to_be_visible()
        assert page.url.endswith(report["rich"].scan_id)
    finally:
        context.close()
