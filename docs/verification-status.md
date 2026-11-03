# Current verification status

Updated 3 November 2026. Implementation, automated verification, live observations,
participant research and release approval are distinct. No complete release or
reader-effectiveness claim is made.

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

The [29 October implementation](literature-alignment-implementation-20261029.md)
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
