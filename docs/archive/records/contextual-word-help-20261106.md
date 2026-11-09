# Contextual word help — 6 November 2026

The application now explains 50 reviewed technical terms where they occur in ordinary reading text. A dotted underline marks each help button. Hover or keyboard focus opens a compact explanation; tapping or clicking can keep it open. Escape or a second tap dismisses it. The pointer can move into the explanation without losing it, and Escape dismisses this help before closing a containing dialog. Popovers fit the visible viewport, including larger text and narrow screens; scrolling away from a word dismisses its explanation.

The shared footer loads the feature on Home, Light, Deep, My devices, Saved reports, Settings and reports. Dynamically loaded report text is supported. Only the first occurrence of a term in a reading block is marked. Buttons, links, labels, summaries, editable fields, raw code/output, live announcements, the existing glossary and export previews are left as their existing controls or text. Help is a reading aid: original text is preserved, and scan evidence, saved guidance and settings are not rewritten. Screen readers receive an associated description. Print output hides the floating help and its instructions. The existing full report glossary remains available.

## Real scan and reader walkthrough

A genuine Light scan targeted only this PC's confirmed active private IPv4 address. It used the production Nmap command builder, parser and assessment rules, with raw XML and JSON retained separately in `PRIVATE-live-evidence`. The scan completed in **37.79 seconds**, recorded **15 port records**, **1 open service**, and **0 rule-based findings**. No finding is a limited result, not proof of safety; a self-scan can differ from another device's view. The report was then opened in an isolated, read-only application instance. No further scan, public CVE request or model generation was used for the UI review.

`TERMS-REVIEW.md` records the first-time-reader questions and all 50 definitions. This is a developer walkthrough, not evidence that representative users understood the terms.

## Verification

- Full offline gate: **1,056 Python tests passed; five skipped**, with no failures or errors. The 187 excluded cases were the browser and separately opted-in live/study checks. The earlier ten Windows permission-related failures pass in this run with the required process permissions.
- **324 JavaScript tests across 21 suites passed**, including five new definition/matching regressions. Ruff lint, formatting and all JavaScript syntax checks passed.
- **18 new help browser checks passed** across Chromium, Firefox and WebKit: hover transfer/dismissal, focus descriptions, Escape, click and touch toggles, dynamic text, excluded controls/output, modal behaviour, page integration and 320px larger-text layouts in both themes.
- **Three final scroll-dismissal checks passed**, one per browser, after the final viewport-position correction.
- **32 existing export/history browser checks passed** on the final working tree, including export focus, narrow layouts, text spacing, forced colours, retry and complete history-page rendering.
- The three actual application screenshots were visually reviewed. `visual-review.json` records **zero page errors** in that capture.

Earlier failed browser attempts and the temporary diagnostic remain in this evidence directory; their outcomes are not overwritten or counted as passes. The first hover test attempted to target a heading covered by the popover. The corrected test moves the pointer to a clear viewport corner and still requires dismissal. Pointer tracking also uses actual enter/leave events. The separate scroll check confirms dismissal when the original word leaves view.

These are local checks of an uncommitted working tree based on `72b717f`; they do not establish a new GitHub Actions result or independent accessibility certification. No commit, push, merge, normal application restart or normal-store mutation was performed. Raw originals, isolated application data and the private preview session are excluded from the supporting-materials bundle.

## Implementation and evidence

- `app/static/js/word-definitions.mjs`: reviewed definitions and whole-word/phrase matching; preserves case and source text, avoids identifiers and URLs.
- `app/static/js/word-help.mjs`: safe DOM text construction, dynamic enhancement, associated descriptions, pointer/focus/touch handling and viewport positioning. It makes no API requests and writes no browser storage.
- `app/static/css/app.css`: inline word styling, theme-aware popovers, focus, forced colours and print rules.
- Shared footer plus the three template stylesheet references: site-wide loading and refreshed CSS cache tags.
- `tests/word_help_ui.test.mjs`, `tests/browser_test_word_help.py`, `scripts/check.py`: retained regressions and regular check integration.

`implementation-code/` contains the two main modules, the CSS excerpt and both new test files for the implementation chapter. `source-state.json` records hashes and the dirty source revision. JUnit files, complete check logs, the redacted report and scan facts are retained alongside the screenshots.
