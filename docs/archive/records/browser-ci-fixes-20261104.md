# Browser CI corrections — 4 November 2026

The corrections below are **applied to the local working tree**. The latest hosted
run remains the failed 72b717f run. No new hosted pass, push, merge or release
approval is claimed.

## Export keyboard traversal

The export preview now explicitly wraps Tab and Shift+Tab inside the open modal,
including keyboard-focusable table regions. It recomputes the visible/enabled
tabbable list for each keypress, so preview loading, replacement and retry do not
leave stale entries. Heading/status focus enters the current cycle correctly.
Wrapping allows the browser to bring the newly focused control into view.
Escape and browser modifier shortcuts keep their native handling, and Close/Escape
return focus to the triggering button as before. Privacy defaults and saved report
content are unchanged. The export import and scan entry-point cache tags were updated.

New component regressions were first run against the old implementation: **two
failed, eleven passed**. After correction, all **13 export component tests pass**.
The existing real-browser regression remains and now also explicitly checks both
wrap boundaries, heading entry and focused-target viewport visibility.

## Saved reports navigation

The two affected history browser suites now navigate to `domcontentloaded`, then
use their existing functional readiness checks. All 18 history navigation calls
were updated across those two suites. Exact row counts, `data-phase=ready`, bounded
page-request counts, pagination and failure/retry assertions remain. No default
timeout was increased, no test was skipped, and the production history controller
was not changed. This addresses the observed wait for the global `load` event after
the page and report data were already rendered; a new hosted run must confirm it.

## Verification and limits

- Final JavaScript: **319 passes across 20 suites**, in the current working tree.
  This includes the earlier uncommitted address-timestamp regression; a fix-only
  branch based on 72b717f will have a different total.
- Focused Python layout, static asset and export checks: **37 passed**.
- Ruff across app/tests/scripts: **passed**; **215 Python files formatted**.
- JavaScript syntax and repository whitespace checks: **passed**.
- Local browser attempt: **setup error before any test body ran**, retained in
  `fix-browser-attempt.xml` (WinError 5 named-pipe access denied).

An isolated branch upload was attempted so hosted browsers could verify the fix.
The GitHub integration rejected tree creation with **403 Resource not accessible
by integration**. Native Git worktree/clone attempts also encountered Windows
write/pipe permission errors. No branch was pushed and no GitHub workflow was rerun.
No protections were weakened. Existing uncommitted timestamp/documentation work
was preserved, and no private scan evidence was included in the publication set.

`browser-ci-fixes.patch` contains only the seven fix files, against 72b717f. Complete
copies and hashes are in `fixed-source/` and `fix-manifest.json`. Earlier failing
logs, before/after results and the original GitHub review remain separate evidence.

## Publish from your normal project terminal

The fixes are already applied in the project; **do not apply the patch again there**.
The following stages only the seven fix files, leaving the other changes unstaged:

```powershell
git switch -c fix/export-focus-history-navigation-20261104
git add -- app/static/js/report-export.mjs app/static/js/scan.js app/templates/scan.html tests/browser_test_history_management.py tests/browser_test_history_scroll.py tests/browser_test_ui_polish.py tests/report_export_ui.test.mjs
git diff --cached --stat
git commit -m "Contain export keyboard focus and await history readiness"
git push -u origin fix/export-focus-history-navigation-20261104
```

The existing workflow will run on that branch push. Check the full offline,
security and Chromium/Firefox/WebKit matrix. Keep any newly exposed failures;
passing local components alone does not turn the old hosted run green.
