# UI and UX polish 3 November 2026

Scope: a multi-agent source review led by the agent familiar with the existing designs, followed by focused interface corrections. Existing source was clean before this work. The project remains FastAPI with local JSON; scanner scope, deterministic rules, AI matching policy and normal saved evidence were not changed.

## Implemented changes

- Settings keeps a saved adapter even when availability returns no adapters or a different list. The saved option and hint make the uncertainty explicit. An unrelated edit cannot silently change it to Automatic; backend validation still decides whether an unavailable adapter can be saved.
- Network and scanner fields are unavailable until settings hydration completes, and remain unavailable after a failed initial load. Display preferences remain independent. Initial HTML also marks these fields disabled so the loading period before the controller runs is covered.
- The export preview has explicit theme colours, backdrop, padding and readable sections. Its existing privacy defaults and source-derived facts are preserved.
- Export buttons use the shared action styles and wrap on small screens. Tables have named, keyboard-focusable horizontal scroll regions; print styles remove the scrolling and wrap table content.
- Export initially focuses its heading. An explicit Retry preview action preserves privacy choices, keeps print/download unavailable until success and moves focus to status before disabling a focused retry action. Closing and Escape still return focus to the initiating control.
- Consecutive practical-help paragraphs now have a scoped gap. Saved reports no longer reserves action-group space when all its action buttons are hidden.
- Settings and Saved reports explain the JavaScript requirement when scripting is unavailable, without implying that a scan or settings change occurred.
- Changed CSS and module references have new version tags. The standard check script now runs the new Settings component regressions.

## Review method and limits

Agents checked the shared UI contract, current templates, controller states and CSS, including existing responsive, forced-colours, reduced-motion and enlarged-text provisions. Findings were separated from unverified layout hypotheses. A global redesign or arbitrary typography change was not justified by source evidence alone.

The existing OS/browser protections were left unchanged. New browser acceptance tests cover export themes, 320px layout, short landscape, enlarged text, text spacing, forced colours, private defaults, keyboard containment, retry and core-page reflow. Settings regressions cover absent adapters and held loading responses. The disabled-JavaScript test now covers Settings and Saved reports.

## Verification recorded

- Final JavaScript component tests: **315 passed across 20 suites**.
- Final focused Python checks for layout/assets/settings compatibility/report export: **39 passed**.
- Ruff lint, formatting and repository whitespace checks: **passed**.
- Broader offline invocation: **1,044 passed, 10 failed, 5 skipped, 181 deselected**. Eight process-runner failures directly report Windows access denied, one restore-drill failure reports a temporary-folder access denial, and the subprocess-dependent name-worker assertion also failed. These outcomes are retained; the gate is not relabelled green.
- Browser smoke attempt: **one setup error before any browser test body ran**. Playwright could not create its Windows named-pipe connection. An earlier default temporary-directory attempt failed separately. A task-local inherited-permission scratch fixture allowed setup to proceed, without changing product checks or OS protections; the browser pipe restriction remained.
- No live scans, model generation, public CVE requests, normal-backend restart, commit or push was performed.

## Remaining acceptance

Browser-based visual verification is incomplete. No new screenshots, complete pixel review, physical-device/assistive-technology validation, independent approval or complete WCAG-conformance claim is made. The browser test cases are implemented but have not passed on this changed source in this environment.

On a development machine with normal browser-test permissions, run the existing offline gate and the selected Chromium/Firefox browser gate described in docs/testing.md. At minimum run tests/browser_test_ui_polish.py, tests/browser_test_settings_ui.py, tests/browser_test_appearance.py and tests/browser_test_inclusive_accessibility.py with both engines and retain outcomes. Do not weaken OS controls, hide failures or submit network scans to make the gate pass.

Private execution records: .test-artifacts/ui-polish-20261103/. The initial failed browser attempts remain separate from the passing component checks.
