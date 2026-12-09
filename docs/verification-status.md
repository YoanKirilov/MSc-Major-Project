# Current verification status

Updated 9 December 2026 for the desktop launcher. Implementation, automated
verification, live observations, participant research and release approval are
distinct. Earlier dated entries retain their own source and acceptance scope.
No complete release or reader-effectiveness claim is made.

## Background startup: 9 December 2026

The follow-up to `45d8a70` makes normal Windows startup windowless. The desktop
shortcut reopens the existing browser session, while a native notification icon
provides Open, Setup help and confirmed shutdown. Errors, `--window`, other platforms,
or an unavailable notification area retain visible recovery controls.

| Evidence | Local result |
| --- | --- |
| Full offline gate | 1,106 Python passes, six skips and 188 opt-in deselections; 325 JavaScript tests, syntax, lint, formatting and whitespace checks passed |
| Native Windows integration | Hidden startup, second-process authenticated reopen, native notification callback, three valid session opens, backend shutdown and notification-icon removal passed in an isolated empty store |
| Installed package | Fresh pinned build/install passed, including the notification module, GUI entry point, seven pages, 36 assets and synthetic report lifecycle |
| Security | Pinned dependency audits passed; 17 low static findings, zero medium/high findings and zero potential secrets |

The first package attempt inherited the development import path and failed its
fresh builder's dependency check. Repeating the gate without that path passed;
the failed invocation remains in the local evidence. No new network scan, model
request, reader study or independent accessibility acceptance is established by
these checks. The earlier window-based launcher record below retains its original
revision. Hosted outcomes remain separately visible in GitHub Actions.

## Desktop launcher: 9 December 2026

Verified source: [`89a420d` (Add one-click desktop launcher for NetGuard)](https://github.com/YoanKirilov/MSc-Major-Project/commit/89a420de7ba868e37bc50ab7eed28a2bdb04096e).
The change is on [PR #1](https://github.com/YoanKirilov/MSc-Major-Project/pull/1),
separate from default-branch merge and release approval.

| Evidence | Local outcome and boundary |
| --- | --- |
| Full offline gate | 1,096 Python passes, six skips and 188 opt-in deselections; 325 JavaScript tests passed; lint, formatting, syntax and whitespace checks passed |
| Native Windows launcher | Real window/control review; startup and authenticated browser access; a second launcher process reused the first; isolated backend shutdown completed |
| Installed wheel | Fresh pinned installation passed dependency consistency, GUI entry point/module assertions, seven pages, 36 static assets and synthetic report create/reopen/delete/Undo |
| Security gates | Pinned dependency audits reported no known vulnerabilities; 17 low static findings, zero medium/high findings and zero potential secrets were retained in the results |
| Existing store handover | The old idle terminal backend was replaced by the desktop launcher; hashes of all 68 existing `scan.json` records were unchanged |

Tests of opening and closing used an isolated store; the normal-store handover did
not start a scan. Session URLs and original private reports are not published.
The final passing offline gate followed a corrected configuration-isolation defect;
the earlier failed run remains in the local evidence. The security audit used
isolated pinned environments, not an upgrade or audit of every pre-existing local
environment. Raw logs and GUI checks are retained in the author's local
`work/desktop-launcher-20261209/` evidence folder, outside public source.

These results establish the checked software behaviour. They do not establish
home-user comprehension, independent accessibility approval, a new live scan or a
self-contained installer. Read [GitHub Actions](https://github.com/YoanKirilov/MSc-Major-Project/actions/workflows/checks.yml)
for hosted outcomes; local passes are not a claim that every hosted matrix job passed.

## UI and UX polish 3 November 2026

[Change and verification record](archive/records/ui-ux-polish-20261103.md): Settings
preserves unavailable saved adapters and guards loading edits; export receives themed,
responsive controls, table scrolling, explicit retry and keyboard orientation; report
paragraph and empty-action spacing are corrected; no-script feedback is added.

315 JavaScript checks and 39 final focused Python checks passed, with lint/format
and whitespace checks passing. The broader offline invocation retained 1,044 passes,
10 failures, five skips and 181 deselections; process/temporary-path access restrictions
prevent a green gate. Browser setup is blocked by Windows named-pipe access before
any test body ran. Current visual and complete release acceptance remain incomplete.
No live scan, model call or public CVE request was made.

Earlier entries below retain their original 29 October scope and dates.

## Latest CVE content verification

The [CVE content change and second review](archive/records/cve-content-improvements-20261029.md)
passed the final complete offline gate: **1,054 Python passes**, five Windows
privilege skips and 169 opt-in deselections; all JavaScript, syntax, lint and
214-file formatting checks passed. The CVE-specific Chromium/Firefox subset
recorded **20 passes**, including old saved lookups, recovery and four widths.
Artifacts: `.test-artifacts/checks-93cd0b3151/` and
`.test-artifacts/cve-improvements-20261029/`.

Three saved research examples were re-examined without new scans, public CVE
lookups or actual model calls. All 853 normal scan files remained unchanged.
A QA-only native mDNS dependency restriction was repaired with the same pinned
package's supported pure-Python build; the earlier failed gate remains recorded.
These results establish automated behaviour, not reader comprehension or a new
live network/release acceptance result.

## Other 29 October source changes: acceptance incomplete

The [29 October implementation](archive/records/literature-alignment-implementation-20261029.md)
corrects attempt counting, separates Windows monitoring/full binding, normalises
text line endings in build identities, simplifies recovery and prepares evaluation tools.

| Evidence | Recorded outcome |
| --- | --- |
| Focused reliability regressions | 95 passed in an isolated synthetic store |
| Evaluation/safety unit subset | 13 passed before later final validation edits |
| Background offline gate | Exit 0; 1,019 Python passes, five Windows privilege skips, 167 opt-in deselections; JavaScript/syntax/lint/format steps completed |
| Offline reading kit | Five fictional scenarios, original/fixed views; zero fabricated AI views or reader results |
| Actual local Ollama preparation | Five model views generated; all five revalidated read-only during documentation organisation; independent participant-material review remains required |
| Changed Chromium/Firefox acceptance | CVE subset now passed as above; broader changed recovery/evaluation UI acceptance remains pending after the earlier interruption |
| Fresh installed wheel/security gates for final source | Not completed for this source; old passes remain historical |
| New live scan/lab accuracy | Not run for the 29 October changes |

The background gate is `.test-artifacts/checks-98179fe0fa/`. It is evidence from its
execution point, not final frozen-source sign-off on subsequent edits. Provider
materials are `.test-artifacts/reading-kit-20261029-ollama/`. The session was
interrupted: final browser/package checks and live reliability validation must be
resumed deliberately. Do not infer a pass from a missing result file.

## Most recent live pair: 28 October

[Full record](archive/records/verification-review-20261028.md): Light retained **5/9**
completed device checks; Deep completed **0/1** selected check. Both stopped on a
local Nmap-interface `list_timeout`; the complete-coverage gate correctly failed.
The saved workflow, refresh, exports and four viewports passed. Replay reproduced
75 service records/four findings and revalidated six AI records. One unrelated host
also remained unreachable after retries; that is not proof of a scanner defect.

Full Chromium/Firefox then recorded 326 passes/four stale wording-assertion failures.
The two assertions were corrected and their four focused engine cases passed. The
failed full invocation is retained rather than relabelled green. All 853 normal
evidence files remained unchanged in that review. These results precede 29 October.

## Earlier evidence and outstanding external work

- [27 October fixes/live record](archive/records/rest-fixes-20261027.md): Light 10/10,
  Deep 1/1; 13 AI records revalidated. This does not erase the later recurrence.
- [Earlier verification index](archive/snapshots/verification-status-20261029.md)
  retains revision-specific security/package/browser/hosted results and failures.
- WebKit navigation remains deferred; neither its collector nor CI matrix is disabled.
- Actual reader/assistive-technology studies, matched comparator measurements and
  the intended live Ubuntu lab are not completed by automated tests.
- No commit, push or new hosted-CI result is asserted by this documentation update.

Current runtime health requires a fresh check. Historical build IDs and statements
that a backend was ready/running are not live status monitors.

## 3 November local model comparison and address timestamp

[The completed comparison](model-comparison-20261103.md) records 54 real local
provider requests across three models, six synthetic cases and three repetitions.
Exact payloads, raw responses, model digests and performance measurements are in
the workspace supporting-materials supplement `model-comparison-20261103/`.
This supplies model-provider measurements; it does not complete the separate
reader/comprehension, assistive-technology or intended Ubuntu lab evaluation.

The saved-device API and UI now pair the last recorded address with its own
observation timestamp. Focused verification: 38 Python and 23 JavaScript checks
passed; Ruff, JavaScript syntax and whitespace checks passed. Browser verification
remains blocked by WinError 5 named-pipe denial; computer-use fallback could not
initialise its Node runtime. No browser pass, hosted CI pass, independent release
approval or new commit is claimed. These are local changes after base 72b717f.

## Browser CI corrections 4 November 2026

[Correction record](archive/records/browser-ci-fixes-20261104.md): explicit export
Tab/Shift+Tab wrapping, dynamic table-region traversal and history navigation
readiness changes are applied locally. The two new failing focus regressions now
pass. All 319 current JavaScript checks and 37 focused Python checks passed, as did
lint, formatting and syntax/whitespace checks. The browser attempt was blocked at
setup by Windows named-pipe permissions; no browser test body passed in that run.

GitHub publication was blocked by the integration's write-access 403 and native
Git permission/pipe failures. The seven-file patch is retained in the workspace
GitHub-review evidence folder. No push, hosted rerun, merge or new hosted pass is
claimed; the original 72b717f failures remain part of the record. Earlier timestamp
and documentation changes remain uncommitted and were not included in the patch.

## Contextual word help 6 November 2026

[Implementation and verification record](archive/records/contextual-word-help-20261106.md): 50 reviewed terms now have inline hover/focus/touch explanations. The genuine Light self-scan and read-only UI review are retained separately. Full offline verification passed (1,056 Python tests; five skipped), as did 324 JavaScript tests, 18 new browser cases, three final scroll checks and 32 export/history cases across Chromium, Firefox and WebKit. Lint, formatting and syntax checks passed. Earlier Windows permission failures passed with the required process permissions. These local results do not establish a new hosted GitHub pass, a participant usability study or independent accessibility approval.
