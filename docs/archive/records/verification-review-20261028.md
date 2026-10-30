# Live scans and verification review - 28 October 2026

> Historical record. Its plans, counts and runtime statements apply to the recorded revision, not the current release. See the [documentation guide](../../README.md) and [current verification status](../../verification-status.md).


Status: review complete; live checks finished with incomplete coverage. Two stale
browser assertions were corrected and their four engine cases passed. The live
reliability and aggregate-count findings remain open. This is not a complete
live scan pass or a new green full-browser invocation.

## Scope and method

Repeat the authorised Light scan of the home range and Deep scan of this Windows
computer, using a new isolated JSON store. Verify running-refresh recovery,
analysis before report opening, coverage, saved scanner evidence, AI wording,
report/inventory/export behaviour and responsive layouts. Then run offline,
Chromium/Firefox, package and security checks and review the scan architecture.
Preserve normal evidence and existing changes. WebKit navigation remains explicitly
deferred; no WebKit or hosted-CI pass is claimed.

Private artifacts: `.test-artifacts/recheck-live-20261028/`.

## Preflight

- Fresh strict adapter checks confirmed the previously authorised home range and
  this computer's address. The first sandboxed query was denied by Windows CIM
  permissions; the same read-only preflight outside the sandbox passed. That
  sandbox limitation is not counted as a failed application scan.
- Normal backend is reachable with contract 3 and build `5ef8b4b9ad40e95f807b`.
  Current source hashes as `ba42108dd714bdff672e`. Comparing all packaged app
  files with the last tested wheel found only line-ending differences in
  `app/templates/dashboard.html`; its contents match after CRLF/LF normalisation.
  Served static assets match. No functional source difference or reason to stop
  the user's backend was established by this comparison.
- Nmap reports 7.991; local Ollama reports `llama3.2:3b` available. Two fresh scan
  submissions were made through the isolated browser flow, with Pi-hole disabled.
- Repository HEAD advanced from `a131355` to `f61978f` during the review. This check
  performed no Git writes; the final frozen-file comparison still confirms all
  application bytes unchanged and only the documented test assertions modified.

## Findings and recommendations

1. **High - intermittent local interface enumeration still interrupts real
   scans.** Both jobs stopped on `NETWORK_INTERRUPTED/list_timeout`: Nmap's local
   `--iflist` query exceeded its five-second deadline. Diagnostics show 30 fresh
   queries, 26 joined reads, zero milliseconds of executor queue delay and a
   5,061 ms failed query. This rules out executor queue delay for this recorded
   failure; it does not establish the underlying Nmap/Npcap/Windows cause.
   Sharing works, but it does not make the original failure fully resolved.
   Three subsequent strict local-only snapshots passed in 2.720/3.249/2.662 s
   with the same connection. Preserve the safety stop and investigate bounded,
   serial enumeration timing under scan load before choosing a monitoring
   change. Do not reuse stale authorisation, assume the network changed, or
   increase timeouts merely to obtain a passing pair.
2. **Medium - the aggregate attempted-device count can include an unstarted
   probe.** Saved Light coverage records `service_attempted_count = 7`, but only
   six targets have `attempts > 0`. Seven terminal attempt records exist because
   the unreachable device was tried twice; this field is intended to count
   devices, not individual retries. In `supervisor.py`, `mark_running` increments
   the aggregate before the per-attempt guard succeeds. Move the first-attempt
   increment to the successful guarded attempt checkpoint, keeping retries from
   incrementing it again. Add a regression for guard failure after a worker
   obtains capacity but before it invokes the scanner, and check export wording.
   Do not rewrite historical scan evidence to conceal this inconsistency.
   An isolated synthetic reproducer confirms this independently of device or
   Windows timing: zero scanner invocations/zero per-target attempts/zero terminal
   attempt records, but the aggregate is one. Its expected fault log and JSON are
   retained under `attempt-count-reproducer*` in the private artifact folder.
3. **Low - build freshness can give a false restart warning after line-ending
   changes.** `source_build_id` hashes raw source bytes, including CRLF/LF. A
   formatting-only change therefore makes the normal backend appear outdated.
   Consider canonical line endings when hashing textual build inputs, with tests
   proving that actual Python/JavaScript/template changes still invalidate the
   identity. This does not establish a functional runtime defect.

## Usability recommendations

- The saved mobile Deep report explains the missing assessment correctly, but
  three warning paragraphs push the retry button nearly a full screen down.
  Lead with one short sentence about being unable to confirm this computer's
  current network, retain the concrete technical cause in expandable details,
  and group optional-name/certificate and self-scan qualifications below the
  recovery action. Preserve visibility of incomplete coverage and keyboard access.
- Hide zero-valued priority categories on a report with no completed checks and
  no review items. Keep the explicit unchecked count and the statement that no
  safety conclusion is available; reduce repeated explanations of empty categories.
- Names are missing in this pair: five PTR lookups timed out, no mDNS observation
  was saved, and the optional enrichment stage was not reached. This is not
  evidence that the richer naming code deleted names. Make the distinction
  between a source returning no name and a naming stage not running easier to
  see, while keeping manual nicknames separate from device identity.

## Live outcomes and evidence

Exactly two scans were submitted. Light finished partial: **5/9 discovered device
checks completed**, with five answering features, four review items (two low/two
informational), two errors and one warning. One device remained unreachable after
two checks; three further devices were left unchecked by the network stop. Deep
finished failed: **0/1 selected device checks completed**, with no assessed device,
one error and two warnings. Its self-scan/local-routing warning is expected; the
additional optional-stage warning accurately reports work not performed.

The helper's `--require-complete` gate exited **1**, deliberately rejecting this
incomplete pair. `flow_passed = true` and `scan_pair_completed = false` are saved
separately. Both jobs survived refresh, waited for automatic AI preparation and
opened their saved reports. No browser page errors or overflow were recorded at
320/390/768/1440 px. Two private export previews and inventory filters/reset/return
context passed; comparison/feature sections remain accessible.

Read-only replay reproduced **75 service records and all four findings** from
completed Light checks; no completed-check raw output was missing. All **six AI
records** (four review items/two overviews) revalidated under prompt 4.4.1 with
zero rejected fields or fallback reasons and no recorded device identifiers/raw
XML in inputs. Deep's overview explicitly says the scan could not assess device
security. Ready AI wording does not make an incomplete scan complete.

All actually started attempts retain terminal metadata, including the interrupted
Deep worker. Targets not probed retain zero attempts and no invented exit codes.
The aggregate counter mismatch described above is separate from these intact
per-target attempt records. The prior clean pair remains historical evidence;
it is not substituted for this failed complete-coverage gate.

## Other verification

- Offline `.test-artifacts/checks-21f9770317/`: **1,008 Python passes**, five Windows
  privilege skips/167 opt-in deselections; **305 JavaScript passes**, 30 syntax
  checks, lint and 208-file formatting passed.
- Fresh offline wheel `.test-artifacts/package-824f090660/`: pinned build/runtime
  installation and dependency consistency passed; seven pages, 32 static assets
  and synthetic create/reopen/delete/Undo passed.
- Fresh security `.test-artifacts/security-a2ef3bb04e/`: both complete dependency
  graphs have no known advisories in this audit, 16 low/zero medium-high static
  findings, zero potential secrets. No advisory ignores or dependency changes.
- Full Chromium/Firefox `.test-artifacts/checks-a7398551cf/`: **326 passed/four
  failed**, with no skipped browser cases. All failures were two old assertions
  expecting "4 recorded in total"/"100 recorded in total", each in both engines.
  Actual text correctly distinguishes addresses found, completed checks and
  unfinished checks. `tests/browser_test_ui_ux.py` now asserts the full relevant
  counts: four found/three checked/one unfinished, and 100 found/100 checked/zero
  unfinished. Filtering, card counts and retained search-state checks remain.
- Focused correction `.test-artifacts/recheck-browser-recovery-20261028-final/`:
  **four passes**, no errors/skips, in 24.07 s. Test-file lint/format and repository
  whitespace checks passed. This closes the stale-assertion failures; the earlier
  failed full invocation is retained rather than relabelled green. No application
  wording, timeout, focus check, error collector, origin rule or WebKit test changed.
  An initial sandboxed focused attempt had four setup errors before browser tests
  ran: its temp/cache folder could not be initialised. A fresh, explicitly created
  folder with normal local permissions was used for the successful rerun.
- Import reachability and shipped-page/asset checks passed in the offline suite.
  Additional literal-reference inspection found no orphan application modules or
  static assets. This does not prove every function is necessary; there was no
  justified deletion or broad reorganisation, so source was preserved.
- Final integrity: **853 normal evidence files unchanged**. Of **274 frozen
  app/test/script/workflow/lock inputs**, only the documented two assertions in
  `tests/browser_test_ui_ux.py` changed; **all application source is unchanged**
  and no unexpected input changed. The earlier pre-correction integrity snapshot
  and later `post-browser-integrity.json` are both retained. The test listener on port
  47339 is closed and its launcher/child were independently confirmed absent.
  The normal backend was not restarted: Nmap/Ollama ready, storage OK, zero active
  scans. Its byte-level freshness flag remains true because of the template
  line-ending difference, not a demonstrated functional source change.

One fresh bounded NVD lookup using a software fingerprint saved by this Light
scan completed: no version-specific references were returned, while **five
same-product references** were retained from 35 examined records, with dates and
explicit limited-selection metadata. No record lacked usable product applicability;
the related search was not interrupted. This verifies related research without
claiming the device has those vulnerabilities. Only the public software fingerprint
was sent; the result is a separate private artifact, not a normal report edit.

The full browser run's reported wall time was 11:20:31, including very long
setup/teardown intervals across a tool-approval interruption. A read-only progress
query's automatic permission review timed out; it made no changes. Existing test
output remained available, and subsequent verification completed. These wall times
are not usable as a browser or application performance benchmark; no sleep/driver
root cause is established by them.

WebKit, hosted CI, participant studies, physical assistive-technology testing and
the Ubuntu lab are not verified by this run. No commit/push was performed by this
check. Application
fixes proposed above have not been implemented by this review.
