# NetGuard AI (Network Assessor)

> Historical record. Its plans, counts and runtime statements apply to the recorded revision, not the current release. See the [documentation guide](../../README.md) and [current verification status](../../verification-status.md).


Current verification: [status by revision and evidence type](../../verification-status.md).
Latest recheck: [28 October live scans and remaining issues](../records/verification-review-20261028.md).
Light retained 5/9 checks; Deep stopped before completing its selected check.
The intermittent local-interface timeout recurred; a complete live pass is not
claimed. Saved results and six AI records validated; offline, package and security
checks passed. Chromium/Firefox recorded 326 passes and four stale assertion
failures; the assertions were corrected and their four focused cases passed.
Normal reports remain unchanged. WebKit remains deferred.

Latest fixes: [27 October monitoring, attempt records and simpler reports](../records/rest-fixes-20261027.md).
Fresh Light completed 10/10 device checks; Deep completed 1/1 this-PC check.
Evidence replay and all 13 AI records validated. The updated app is running;
WebKit navigation is deferred at the owner's request. Offline, focused Chromium/
Firefox, security and installed-package checks passed. No new hosted pass is claimed.

Preceding recheck: [27 October live scans and remaining issues](../records/verification-review-20261027.md).
Light retained two of six device checks; Deep stopped before completing this-PC
checks. Both stopped safely on an intermittent local interface-query timeout.
Saved evidence, AI validation, refresh and report access passed; successful full
Light/Deep completion is not claimed. See the recheck for fresh automated results.
Chromium/Firefox passed 163 cases each; WebKit recorded one intermittent navigation
error despite 163 passing cases. The full verification is not entirely green.

Latest work: [27 October fixes and improved CVE research](../records/fixes-cve-20261027.md).
CVE lookup includes related cases for the same detected software across other or
unknown versions, with dates and explicit applicability limits. Navigation/read
cleanup, keyboard acceptance and dependency patches are implemented locally.
The dependency audit, installed-package and offline checks passed. Full Chromium/
WebKit suites passed 163 cases each; Firefox passed 162 plus final focused recovery
checks. The normal runtime is updated and restarted; Nmap and Ollama are ready,
and the served build matches source. No commit, push or new hosted-CI pass is claimed.
The [26 October live review](../records/full-review-20261026.md) retains the preceding
Light/Deep scan results and the original failures; no new device scan was started
for the 27 October implementation.

### Earlier execution snapshots

Latest execution: [code organisation and fresh live checks](../records/organisation-live-verification-20261021.md).
Deep completed; Light stopped safely when a Windows connection query timed out.
Offline, browser, security and installed-package checks passed; a complete live
pass is not claimed. Existing reports are unchanged. Normal backend restart and
Windows-query reliability work remain necessary.

## Previous implementation records

Latest fixes: [21 October scan-start, recovery, network diagnostics and coverage](../records/issue-fixes-20261021.md).
All four reproduced issues are fixed locally and verified; restart the backend
task when idle, reopen its session link and reload tabs to use the new backend code.
Latest recheck: [21 October live results and open issues](../records/live-review-20261021.md).
Deep completed; Light was interrupted by interface verification. Four new recovery/
wording/diagnostic edges were documented in that review and fixed in the follow-up above.
Latest implementation: [20-21 October findings and verification](../records/findings-implementation-20261020.md).
The trust-bundle/tooling update, refresh-safe scan-start receipts and build-freshness
checks are implemented locally. Security, offline and installed-package gates passed.
The normal backend needs a task restart to load API contract 3; finish active work
first, reopen its session link and reload tabs. No commit or push was made.
The [preceding live review](../records/live-review-20261020.md) retains its original results:
Light had one unreachable device after two attempts; Deep completed.

The [19 October post-review implementation](../records/post-review-implementation-20261019.md)
fixes queue-expired targeted retry, unknown CVE mappings and shared-thread DNS
isolation. It adds bounded cross-tab CVE receipts, optional naming diagnostics and
running-build checks. Rich synthetic history, installed-package and focused browser
checks complement the full offline gate; the linked record separates live results
from simulation and pending reader/assistive-technology work. Finish active work
before subsequent code/dependency upgrades and backend-task restarts.
No new hosted CI result is claimed for unpublished work.

## Earlier implementation records

These dated records retain their original test totals and limitations. Use the
verification index above for current status.

Latest fixes: [CVE recovery, real security headers and clearer reports](../records/remaining-fixes-20261018.md).
CVE lookups now have their own bounded deadline and GET-only saved-reference
recovery after a lost reply. Actual response headers enforce the self-only policy;
startup assets, report wording and duplicate accessibility content were corrected.
Existing Light/Deep reports passed responsive/export/inventory checks without new
scans or evidence changes. Restart the backend task once to load the server changes.
Final offline checks passed 914 Python and 261 JavaScript tests; 23 focused browser
cases and the installed-package check passed separately. The linked record includes
the broad run's initial failures and the affected reruns, not an inferred full-matrix pass.
[GitHub run 23](https://github.com/YoanKirilov/MSc-Major-Project/actions/runs/39079432854)
passed all thirteen baseline jobs, including hosted WebKit. The newer changes are
local, not a new hosted result; local Windows WebKit is still OS-blocked. The
[preceding live review](../records/live-review-20261018.md) retains the original scan
results and findings. Dated records below preserve their original verification limits.

Latest follow-up: [local Ollama recovery and related CVE research](../records/cve-and-ollama-followup-20261015.md).
The app starts installed local Ollama when needed, keeps its installed model warm
and allows a bounded slow-start grace period. No model download or system-service
change is made. Reports no longer show the AI-outage banner or manual wording-retry
button; source/fallback metadata remains available in Supporting information.
CVE research separates recorded-version references from related-product leads,
including products whose version was not identified. Neither confirms a flaw on a
device. Retry unfinished checks still targets only unfinished selected hosts in a
new linked report, not the whole network.

Latest UI follow-up: [edit recovery and confirmed title saves](../records/ui-ux-review2-20261015.md).
Unsaved report edits and failed checklist drafts receive conditional browser leave
protection. Title confirmations require a matching newer response; uncertain saves
retain the draft. The browser guard is best-effort, not persistent draft storage.

Inclusive interface follow-up: [implementation and verification](../records/inclusive-ui-implementation-20261015.md).
Reports use clearer wording and can open the exact device chosen in My devices.
Device cards put recognition, last checks and review needs first; detailed history
remains available. Settings and reports share theme/text choices, and save feedback
avoids duplicate live updates. The home layout and Supporting information dialog
are retained. Actual screen-reader/physical-phone and inclusive reader sessions
remain evaluation work, not certified results.

Latest Settings simplification: [periodic-check removal](../records/periodic-removal-20261014.md).
Scans run only when explicitly requested; periodic checking and its settings/API
have been removed. Existing saved reports and legacy scheduling files are not
deleted. Display preferences retain colour theme and text size; reduced motion
follows the device automatically, without an extra switch.

Latest follow-up: [third comparison and verification](../records/competitive-round3-20261014.md).
My devices remembers this tab's applied search, view, page and reading position
when returning from a report. It does not save drafts or scan permission. Optional
Windows-name checks reject ambiguous replies and retain no logged-in usernames.

Latest follow-up: [second scanner/UX comparison and verification](../records/competitive-round2-20261014.md).
My devices has whole-inventory views for favourites, recognition labels, unfinished
checks and review items. Label saves require a matching newer receipt. Certificate
date explanations now use the recorded check time and complete evidence, not the
date on which an old report is reopened; date validity is not a safety verdict.

Latest implementation: [device-first experience and focused assessment](../records/competitive-improvements-20261014.md).
My devices organises saved observations and separate room/favourite/recognition
labels. Reports expose compatible changes, device/task shortcuts, feature groups
and privacy-aware print/PDF/CSV previews. These do not turn saved observations
into a live presence or safety verdict. Deep adds bounded SMB version/signing
checks. The briefly introduced periodic-check feature has since been removed;
scanning is user-initiated. JSON storage is retained.
Finish active jobs, restart the backend task and reload the browser for the new
Python endpoints. Dated records below describe earlier versions, not missing
current features or the final test totals.

Current development: [12 October beginner-reading fixes](../records/readability-fixes-20261012.md),
[eight UI/UX follow-ups](../records/ui-ux-followups-20261009.md),
[UI/UX fixes and verification](../records/ui-ux-implementation-20261009.md),
[8 October home live review and fixes](../records/home-live-review-20261008.md),
[current architecture](../../architecture-current.md), and
[private JSON backup/restore](../../storage-backups.md). Dated test logs describe the
version tested at that time; see [testing status](../../testing.md) for verification.

The latest [viewport/list fix](../records/history-viewport-20261014.md) replaces gesture-gated
reveal with a complete native list of at most 24 summaries per numbered page.
Rows are available to scrolling, End, keyboard and browser Find immediately; a
feature-detected viewport effect is decorative only. Pages never grow infinitely.
Select this page chooses its eligible rows, including offscreen rows, but never
another page. Select individual reports or a page for deletion, confirm the selection, and Undo the last
acknowledged batch. Removal keeps a bounded private recovery copy; it is not secure
erasure or immediate disk-space cleanup. Current verification/limits are recorded
separately from the earlier presentation checks: the final offline gate passed
653 Python/190 JavaScript cases with five Windows link-privilege skips. Installed
functional checks and the final 96-file installed hash comparison passed, as did
50 scoped Chromium/Firefox browser cases and six affected regressions. Those local
WebKit checks were blocked by Windows startup policy; later hosted verification is
linked above. Earlier harness failures and external checks remain distinguished in
the dated record. Let active scans finish, restart the backend task, then reload
the browser to load both the new API and interface.

The earlier same-day [combined design polish](../records/design-polish-20261013.md) adds clearer
running/reconnecting messages, accessible task progress, inline Deep-address errors,
spaced actions and simpler report recovery. Display preferences apply immediately
in Settings; the duplicate header shortcut and Pi-hole setup control were removed.
Omitted legacy Pi-hole settings and historical evidence are preserved. Recent-device choices have separate
saved-check context; its end-of-list next-report controls are superseded by the
bounded report pages above. No scanner/provider/evidence contract
changed, and this update was tested without live scans.

Latest presentation changes give devices a consistent summary and action area,
place mobile explanations beside the selected review item, and separate device
search from review-item search. The complete checklist exposes every saved action;
technical evidence, name uncertainty and incomplete checks remain available.
Settings, history and reports share navigation, labelled editors, inline errors
and keyboard focus behaviour. These changes do not rescan or rewrite evidence.
See the [28-item implementation record](../records/ui-ux-implementation-20261009.md)
for automated verification and remaining physical-device/reader evaluation.

The 12 October follow-up groups feature evidence once per device, shortens review
headings and adds visible practical help, term explanations and safe web-page
precautions. The paragraph alignment choice introduced then has now been replaced
by the 13 October appearance preferences; report prose is left aligned. Full device
addresses search exactly, unchecked cards say “Not assessed”, and transient saved
scan/progress read errors offer retry without starting a replacement scan. Approved
AI wording now uses prompt 4.3.0; factual results and JSON storage are unchanged.

The later same-day follow-up adds **Review items for** a selected device, saved
checklist-status counts before expansion and clearer filtered-task availability.
Technical tables keep readable columns on small screens; repeated unidentified
connection replies are explained without merging findings or their action statuses.
See the [repeat findings and execution record](../records/ui-ux-live-followups-20261012.md).

The latest layout follow-up shows only the final explanation/action wording, keeping
original rules in saved evidence and exports. Bottom supporting options share a
desktop row, wrap on phones and expand into readable wider panels. The shared page
width is slightly larger (1360 px); filtered-result and empty-checklist feedback is
clearer. [Plan and verification](../records/report-layout-final-wording-20261012.md).

The home page now groups both scan choices, device selection, readiness and one
Scan action in a single setup. Duplicate links to separate scan pages are removed;
the existing profile-specific URLs and parallel scans still work. Saved reports
now start empty and reveal one entry per intentional downward scroll gesture.
Keyboard users can follow Scroll to reports and use native scroll keys; numbered
page controls navigate the remaining results. Search applies to the complete library, not only loaded
entries. Light report titles are blue, Deep titles purple, and hover/focus swaps
those colours. [The earlier home/history record](../records/home-history-ux-20261012.md)
preserves the superseded eight-entry implementation.

Accessibility preferences offer Dark/Light appearance and larger text, replacing
paragraph alignment. The separate movement switch has been removed; the device's
reduced-motion setting applies automatically. Report prose is naturally left aligned.
Display choices are remembered separately from evidence and applied across this
browser; device-level reduced motion is always respected. Both palettes include
readable component surfaces and profile/severity colours.
[13 October plan and verification](../records/report-accessibility-20261013.md).

Home scan progress now stays below the setup when starting or refreshing a scan,
without automatic scrolling or changing the setup's top spacing. Recovery still
observes the same job and fixed target. [Fix, checks and next design recommendations](../records/home-progress-position-20261013.md).

Reports now keep bounded per-tab reading position, searches, filters and disclosures
on refresh. Feature-specific titles match across devices/results/tasks; loading is
distinct from zero findings. Compact section navigation, collapse-all tasks and visible
practical setting/page help retain the existing look and saved facts. See the
[follow-up record](../records/ui-ux-followups-20261009.md) for scope and verification.

Earlier changes improve Windows connection verification without weakening the scan
guard, finish aware-UTC report ordering/search/device choices, and explain uncertain
dates without hiding reports. Pinned build tools now support an isolated offline
package check using a prepared wheel cache. Actual concurrent home Light checked
23 of 24 discovered devices (one remained unreachable); this-PC Deep completed.
All 15 Ollama records and saved evidence passed validation. See the
[results, verification and remaining limits](../records/home-live-review-20261008.md).
Dependency audits now include runtime/build/client lockfiles and verify returned
coverage; security-tool pins are checked separately from the application environment.

Earlier same-day [offline organisation](../records/offline-code-review-20261008.md)
separated pure fingerprint validation from online CVE lookup and added test-only
live-work guards. No scan ran while the user was at work.

Earlier live/UI implementation: [nickname and plain-language plan](../records/nickname-guidance-plan-20261007.md)
and [live results and remaining work](../records/followup-live-20261007.md).
Delayed nickname replies cannot replace newer names; naming instructions match their
button. Common Windows/VMware features have conditional, reviewed help, Light explains
whether the scan computer was checked, and duplicate mobile checklists are expandable.
Those older reports preserve an unreachable Light device and a Deep connection-query
timeout; their dated limitations remain intact despite the subsequent query fix.

Earlier implementation: [7 October development plan and execution record](../records/development-plan-20261007.md).
Nicknames now recover safely from a valid backup with an explicit notice and stale-edit
protection. Deep refresh restores the fixed target; the earlier mobile progress
promotion was superseded by the stable below-setup layout on 13 October.
Running scan setup is disabled. Light requests explicitly cap selected addresses at 254.
Naming coverage and a separate, bounded earlier-device observation view clarify what
was and was not recognised. Older reports remain readable and are not backfilled.

Earlier implementation: [6 October fixes and improvements](../records/fixes-and-improvements-20261006.md).
Report titles, checklists, later names and CVE notes now synchronise as one
revision-aware snapshot, without replacing focused controls. Five-job admission
includes saved-report AI retries. Device-specific checklist labels, **Your review
progress** and status filters help organise your own review without implying safety.
Windows service descriptions, recorded gateway roles, self-check limits and reasons
for unavailable comparisons are clearer; technical evidence remains accessible.

NetGuard AI is a local research prototype for assessing an authorised home network or a single lab device. It uses Nmap to record observed devices and services, applies fixed rules to produce findings, and presents the results in plain language. Every new live scan saves its facts, runs local Ollama report preparation, validates and saves the wording, and then opens the report. Scans, settings, and explanations are saved as JSON files on this computer.

The report describes what the selected checks observed. A missing finding does not establish that a device or network is secure. Demo results are labelled separately and do not represent a real scan.

Pi-hole deployment is deferred to the documentation's future-improvements section.
Its prepared optional connector remains inactive and is not part of the current live
evaluation. See [future work](../../evaluation.md#future-improvement-optional-pi-hole-naming).

## What has been built

- A browser dashboard with **Light** and **Deep** scan choices, live progress, cancellation, and scanner status. The result page shows coverage, errors, observed devices and services, safe check output, prioritised findings, recommended steps, and technical details. Findings can be searched and filtered by severity.
- A bounded Light scan of **12 TCP and 3 UDP ports** across an authorised private IPv4 network. It discovers responding hosts, then checks selected services on those hosts.
- A Deep scan of **one explicitly entered host** inside the authorised network. It checks all TCP ports, 25 selected UDP ports, service versions, and a fixed list of safe Nmap scripts. It can take substantially longer than Light. Neither profile runs exploits, password guessing, or packet capture.
- Optional short mDNS discovery in **both Light and Deep**: advertised features, hostnames, ports and selected model/manufacturer hints. These are unverified device claims, not confirmed open services or security findings. Deep retains only announcements for its selected host.
- Both profiles include bounded extra device details: UPnP names/model descriptions, HTTP-to-HTTPS redirect checks, dates from collected certificates, and selective NetBIOS computer names. **More about this device** explains the observations and their sources. Conservative classification and recent-report comparisons help identify possible device types and changes without claiming verified identity.
- Seven deterministic finding rules for selected services, with evidence, severity, limitations, and actions. Device type hints are conservative. Incomplete or failed checks remain visible in the report.
- Automatic Ollama preparation for the report overview and all findings, including reports with no findings or unsuccessful checks. The model selects reviewed alternatives tied to the saved facts. Original guidance remains available; an AI outage opens the factual report with an explicit retry message.
- Actions on a saved report to refresh guidance or retry AI preparation without rescanning. Unfinished host checks can be retried in a new scan limited to those devices. **Saved reports** reopens local history.
- Host checks receive at most two attempts for suitable transient failures, with per-attempt diagnostics and optional XML. Permission/driver errors are not repeatedly retried. Light checks allow up to 180 seconds per host inside Nmap and 210 seconds per process; Deep limits remain 900/960 seconds. Host checks and discovery share two scanner slots. The 30-minute host-stage budget charges active execution, not queue waiting; queue waits have a separate one-hour limit. Unfinished checks remain explicit.
- Device names combine Nmap discovery/service results, reverse DNS and optional mDNS, recording source, time and disagreements. Optional Pi-hole v6 integration adds names from address leases or matched historical records. A failed Pi-hole source does not discard names from another working source. A name does not establish reachability or device identity.
- Local JSON storage with validated documents, per-scan locks, atomic writes, previous-version backups, and compact history summaries. The backend also supports labelled fictional demo data and saved demo runs.
- A loopback-only web server with a bootstrap session URL, an HTTP-only session cookie, and Origin and CSRF checks for changes. The configured scan scope is checked on the server.

## Recent usability and concurrency updates

Report device cards start collapsed at all screen sizes. Each shows its identity,
name qualification, check status and counts in the same order. Expand a device
to see all recorded answering features, identification clues and relevant earlier
observations; supporting detail is not cropped to force equal card heights.
Search and sort devices, or use **Show more devices** to reach the full report.

Use **Review items** for explanations and priorities. On a narrow screen, the
selected explanation appears immediately after its row. **Complete review checklist**
contains every recommended action, with a separate status filter. Your saved
**Checked** status is a personal note, not proof that a repair or safety check passed.
Nickname and report-title edits use labelled dialogs and retain drafts after errors.

Each finding now includes **CVE: published software problems** below its guidance
and reference links. Choose **Check CVEs for this software** when Nmap has recorded
a sufficiently confident, versioned application fingerprint. Both Light and Deep
preserve these fingerprints. Older reports without them remain readable and explain
why a new Deep scan may be needed; a port number alone is never a CVE match.

This explicit online lookup queries the [NIST NVD](https://nvd.nist.gov/developers/vulnerabilities)
with the software fingerprint, not your device addresses, names or report. It saves
up to five possible CVE references with the database total and lookup time. Local
Ollama selects validated plain-language context and next steps; it cannot invent
CVE IDs, links or vulnerability claims. Published technical descriptions stay
expandable. Matches need vendor/version/configuration review and do not change
the scan's findings or severity. No matches does not mean safe.

Reference notes use the existing atomic JSON annotation store and survive reopening.
Successful database results are reused for 24 hours, with a retry for unavailable
AI wording. Internet/database/AI failures leave the factual report available. No API
key or paid service is required. See [CVE implementation and limits](../../cve-references.md).

Network Settings now offer Automatic detection or a saved Manual range, with the
effective range and its source shown. Automatic scans ask you to confirm the current
network, and the request is checked against that range before starting. Windows
detection handles IPv6-first gateway output. Local-announcement errors explain how to
correct a missing or ambiguous connection. Ollama readiness distinguishes a missing
model, an unreachable service and a slow response; progress shows saved elapsed time.
See the [network recovery plan](../records/network-recovery-plan-20261001.md).

The Deep device picker keeps your entered address when refreshed and explains when
it is no longer listed. Choices show the last device-check outcome, not a guarantee
that the device is currently present or safe. History distinguishes no matching
reports from an empty archive and shows unreadable-file warnings separately.
A bounded, rebuildable in-memory search cache speeds repeated history searches while
keeping JSON as the source of truth. See the [1 October implementation plan](../records/library-improvements-plan-20261001.md)
for verification and the pending authorised home-network retest.

Recent usability improvements include a refresh-safe **Gathering device details** stage,
plain-language device cards above the technical table, and targeted Ollama retries that
preserve accepted explanations. Failed devices and historical names remain explicit.
Partly accepted AI wording now offers **Retry remaining wording**. Neutral counts show
the actual priority breakdown, and repeated actions are grouped by affected devices.
Relevant saved web checks appear beside explanations with their limitations.
Reports consistently prefer reviewed plain-language guidance while retaining original
wording and AI provenance. Device cards list observed features; confirmed web services
include safe address-bar instructions. AI preparation shows saved explanation counts
after refresh. Validation errors and busy storage have readable messages, and blocked
browser session storage no longer prevents startup. Settings/report lock acquisition
is limited to five seconds; a busy API operation returns a retryable response.
Use **Add your own nickname** below a device card to assign a local label; edit and clear
it to remove it. Nicknames are not detected names or proof of identity. Reuse across
reports requires a recent, unique same-scope adapter-address match, never just an IP.
The overview's **Recognise or name this device** shortcut opens the relevant device.
Naming controls remain visible when mobile device details are collapsed.
Scan progress shows the reported stages; a single-device Deep check shows **Running**
instead of an uninformative zero-percent completed-device count. This is an activity
indicator, not a time estimate or proof that the device has answered.
Windows/Ubuntu automation is configured in `.github/workflows/checks.yml`; it does not
run live network scans. See [verification status](../../testing.md) and the
[reader-study kit](../../evaluation-session.md).

The [software quality plan](../../quality-plan.md) defines standards-informed targets,
review responsibilities, risks and release gates. The
[requirements matrix](../../quality-traceability.md) links them to implementation and
tests; [the latest quality baseline](../records/quality-evidence-20260928.md) records measured
results and remaining verification. This is not a claim of ISO certification.

The 29 September follow-up distinguishes checked devices from discovered/selected
devices and uses stable finding
ordering and simpler feature labels without changing saved evidence. Responsive checks
cover representative phone, tablet and desktop sizes in three browser engines, not every
physical device. [Repeatable release checks](../../release-checks.md) document the browser,
security and copied-backup recovery commands. Reinstall `requirements-dev.lock` in your
development environment for the updated test dependencies; runtime pins are unchanged.

The original report layout has been restored: first-action guidance is back inside
**Understanding your results**, below the summary. Responsive/accessibility fixes remain.
To run Light and Deep together, open `http://127.0.0.1:8765/light` and
`http://127.0.0.1:8765/deep` in separate tabs after opening the app's session link.
Use your configured port if different. The dedicated pages select their own profile;
enter a device address on Deep and press Scan on each page when ready. No extra scan-tab
button is required. The original dashboard and its new-tab shortcut also remain available.
Each tab is pinned
to its own job ID, survives refresh and cancels only that job. Both use the same authenticated
API and JSON store; no second server or shared-folder lock bypass is needed. The default
limit is five active scan jobs and two Nmap processes overall. AI preparation remains serial and may
wait its turn. Opening a tab alone never starts a scan; each scan still requires an
authorised target. With multiple active jobs and no saved tab selection, the dashboard
offers links to choose which job to reopen.
When all job slots are occupied, setup shows a neutral waiting message instead of a
capacity error alert. It checks availability every three seconds and enables Scan when
a slot is free; it does not queue or automatically submit another scan. The API retains
its capacity limit and returns HTTP 429 to competing requests, which the dashboard also
handles as an inline wait. Five jobs share the scanner resources, so checks may take longer.
Dedicated pages do not automatically attach to the other profile's running job. Nicknames,
settings and saved reports use the same storage; device matching rules for nickname reuse
are unchanged. Finished, visible reports now check for nickname edits every eight seconds,
updating labels without resetting the search or selected finding.
Restart an older running backend once to register the new page routes, then reopen its
session link and refresh the browser.

### Finding devices and saved results

- Report search matches all entered words across names, nicknames, addresses and feature
  descriptions. It filters device cards as well as findings, including devices with no
  findings. **Clear search** restores the list without changing the severity filter.
- Deep setup offers devices from Light reports created in the last seven days within
  the configured network. The observation date is shown because an address may have
  changed. Selecting a device only fills the address; review it before pressing Scan.
- The running overview refreshes every four seconds while visible, with each job's
  stage, progress/report links and an explicit cancellation action.
- Saved reports support text, profile, state and UTC-date filters before pagination.
  **Name this report** adds an optional title without editing the original evidence.
- **Try identifying this address again** asks for authorisation and attempts a bounded
  reverse-DNS lookup plus mDNS when enabled. Later names retain their source and time;
  they are claims about that address, not proof of device identity or new service checks.
- **Compared with earlier scans** displays saved comparison observations and their
  limitations near the overview, with a count of available and unavailable comparisons.
  Missing observations do not establish that an issue was resolved.
- Action checklists offer **To check**, **Checked** and **Need help** in review details
  and grouped next steps. Statuses survive refresh and reopening this report. They record
  your own review, not verified fixes or a safety verdict. Stale edits from another tab
  are rejected and the latest saved notes loaded before you try again.

Titles, action checklists and later name lookups are stored separately in each report's `annotations.json`;
nicknames retain their shared store and conservative matching rules. Optional-data errors
do not hide the original scan results. Large-archive search performance and real-network
name-refresh behaviour still need evaluation. See the
[implementation plan](../records/experience-improvements-plan.md) and [test evidence](../../testing.md).

After updating, restart the backend when no jobs are running, reopen its session link,
and hard-refresh the browser (Ctrl+F5).

## Requirements and installation

- Python **3.11 or newer**.
- Nmap for real scans. Install it separately and make it available on `PATH`, or set `APP_NMAP_PATH` to the executable. On Windows, a normal Nmap installation is detected in the usual Program Files location when possible. Run `doctor` below to verify it. Demo data and offline tests do not need Nmap.
- Ollama and the configured local model for AI explanations. The app checks availability before scanning and attempts report preparation after collection. If Ollama remains unavailable, factual results stay accessible with a retry action.
- Node.js only to run the JavaScript tests.

From the project root in **Windows PowerShell**:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe scripts/bootstrap_trust.py --python .\.venv\Scripts\python.exe --wheelhouse .test-artifacts\trust-bootstrap
.\.venv\Scripts\python.exe -m pip install -r requirements.lock -e .
.\.venv\Scripts\python.exe -m app doctor
.\.venv\Scripts\python.exe -m app serve --port 8765
```

On **Linux/macOS**:

```sh
python3 -m venv .venv
.venv/bin/python scripts/bootstrap_trust.py --python .venv/bin/python --wheelhouse .test-artifacts/trust-bootstrap
.venv/bin/python -m pip install -r requirements.lock -e .
.venv/bin/python -m app doctor
.venv/bin/python -m app serve --port 8765
```

The server opens the application in your default browser after startup and prints an authenticated local URL in the terminal. Keep the server running while using the app. Use `--no-browser` if you prefer to open the printed URL yourself. `network-assessor doctor` and `network-assessor serve` are also available after installation.

The bootstrap verifies pinned pip/certifi wheel hashes before installation; it never
disables TLS or changes operating-system trust. Run it before the first index access
in each project environment. Offline installation needs both verified bootstrap
wheels plus the dependency wheels in its wheelhouse.

The project does **not** automatically read `.env` files. Set environment variables in your shell before starting the server; `.env.example` lists supported settings. Legacy AI on/off values no longer gate automatic report preparation. For pinned installations after bootstrap, use `python -m pip install -r requirements.lock .`; development installs use `python -m pip install -r requirements-dev.lock -e ".[dev]"`.

Network detection uses the active default-route network, not an arbitrary virtual adapter.
If that network is larger than /24, select a smaller authorised range in Settings.
A mismatch with the saved range blocks scanning unless you explicitly select an interface
within that range. Being connected to a network does not grant permission to scan it.

### VS Code and Live Server on this Windows workspace

This workspace has a local VS Code task named **NetGuard: Start backend**. It starts `.venv\Scripts\python.exe -m app serve --port 8765` when the folder opens, if automatic tasks are allowed. You can also run it from **Terminal > Run Task**. The task opens the authenticated app after the server is ready.

Right-click `app/templates/dashboard.html` and choose **Open with Live Server** if you prefer that shortcut. The static preview redirects to the Python app at `http://127.0.0.1:8765/`; Live Server alone cannot run scans or read saved JSON. Refresh the browser after HTML/CSS/JavaScript edits, and restart the Python task after backend changes. If port 8765 is in use, stop the previous backend task before starting another.

For a custom port, open the session URL printed by that backend directly; the
Live Server shortcut does not detect other ports. Keep session links private.
The home/report pages explain disabled JavaScript and module-loading failures;
reloading never submits a replacement scan automatically.

The `.vscode/tasks.json` file contains only **NetGuard: Start backend** and is shared
in Git; other editor settings remain local.
Development installs include `requirements-testclient.lock` through the development
lockfile. This pins Starlette's supported `httpx2` test client separately from the
app's runtime HTTP clients; installed-wheel verification uses the same test pins.
`requirements-build.lock` separately pins the build frontend/backend. Run
`python scripts/check_package.py` for isolated build/install verification, or use
`--offline --wheelhouse <local-directory>` after preparing all dependency wheels.
The offline check refuses package-index access and does not alter the normal app
environment. See [the tested cache and limits](../records/home-live-review-20261008.md).
The deferred [Pi-hole setup guide](../../pihole-setup.md) retains manual configuration
instructions; no separate Pi-hole task is provided.

## Using the application

1. Open the authenticated URL printed when the server starts. If the dashboard reports that Nmap is unavailable, install/configure Nmap and run `doctor` again.
2. Open **Settings** to review the allowed network, choose an interface if needed, check Ollama availability, and optionally enable raw XML retention, mDNS or Pi-hole names. An empty network field uses automatic detection. The allowed network must be a canonical private IPv4 range of `/24` or smaller. Only scan a network or device you own or are authorised to assess.
3. Choose **Light** to check the allowed local range, or **Deep** and enter one host inside that range. The dashboard shows progress from saved scan checkpoints. You can cancel a running scan.
4. Wait through **Making your results easier to understand.** The report then shows findings, observations, coverage and any unfinished checks. If simplification fails, use **Retry report preparation** after restoring Ollama. Saved scan evidence remains visible.
5. Use **Saved reports** to reopen previous results. **Run again** returns to the starting page without launching a scan. Deep reports first offer **Same device**, **Choose another device**, or **Cancel**; the starting page pre-fills the previous address or leaves it empty. Confirm the current device and press **Scan** yourself. Light known-host lists are preserved with an option to use the local network instead. **Retry unfinished device checks** creates a new scan of only eligible unfinished hosts, revalidated against the current authorised range. Guidance refresh and AI preparation use saved evidence without rescanning.

Each scan request must include an authorisation flag. The server restricts discovery to a configured RFC 1918 private IPv4 scope and requires a single in-scope host for Deep scans. A host that does not respond or a port outside the selected checks may still exist; the report makes this coverage limit visible.

### Richer device details in both scan modes

Enable **mDNS** in Settings to collect short local announcements. The browser listens
on the selected local interface for about four seconds, keeping at most 64 announcements
from eight devices. Reaching a limit is disclosed; absence of an announcement does not
mean absence of a device. Known-host scans retain only requested hosts, although mDNS
browsing itself uses local multicast. Only selected model/manufacturer TXT fields are
kept, plus an explicit friendly-name field when advertised, not arbitrary TXT data,
serial numbers or passwords. Up to four service-information lookups run concurrently,
each with a 750 ms wait and one retry, rather than blocking announcement callbacks.
At most 64 distinct service instances are resolved during this bounded window.

The shared extra-information stage has two workers and a 30-second budget, separate
from mDNS, history lookup and process cleanup. It checks at most two observed HTTP
ports per device, follows at most one same-device HTTPS redirect with certificate
verification enabled, and reads at most one UPnP description (64 KiB maximum). It does
not follow external URLs, resolve advertised URL hostnames, log in, or change settings.
Missing or untrusted HTTPS certificates are reported as unverified, not silently accepted.
Certificate expiry information is interpreted from existing Nmap output, not a full
certificate-security audit.

A device without a name and with an observed open file-sharing port can receive one
short NetBIOS lookup on UDP 137. Only its computer name is saved from that lookup,
not any returned username. This is conditional additional traffic beyond Light's base
12 TCP/3 UDP port set. Optional failures leave the original scan evidence accessible.

Comparisons inspect up to ten recent saved live reports from the same configured
network. Changed open services require matching network-adapter addresses, equal scan
profiles/port selections and completed host checks. Reused IPs, duplicated addresses,
incomplete checks and different profiles are not treated as reliable matches. A change
does not prove an attack, and an unmatched device is not labelled a new intruder.
Existing reports are not rewritten; these details appear on newly collected reports.
Raw device metadata remains local and is not added to Ollama input.

If a device does not supply a name this time, a direct name observation from the last
seven days may be shown as **previously reported**. This requires the same configured
network and a matching, nonduplicated MAC address; matching only an IP is insufficient.
The original observation time and source report are retained. Historical names do not
renew their own expiry, override fresh names, establish reachability, or strengthen
device classification. Earlier conflicting names remain marked as conflicting.

### Local AI report preparation

Install Ollama separately, start it locally, and download the default model:

```powershell
ollama pull llama3.2:3b
```

The default provider is Ollama at `http://127.0.0.1:11434`. The dashboard and Settings page report whether the model can be reached. `ollama launch codex` is unrelated to this application's AI integration.

The backend first saves factual scan results, then sends selected structured facts to the loopback Ollama API. IP and MAC addresses, hostnames, device/service IDs and raw scanner output are excluded. The report overview covers device and service counts, findings, coverage, failed checks and next steps. Each accepted sentence must match a reviewed alternative for its source; AI cannot change severity, evidence or rule-based actions.

Requests use batches of up to six items, prioritise higher-severity findings, and have at most two attempts per batch. There is no silent 24-finding cutoff. The 15-minute preparation budget starts after admission to the scan AI slot; queue waiting has a separate one-hour limit. Provider calls retain their own bounded timeout. Accepted batches and progress counts are saved and reused on retry. Failed preparation shows reviewed rule-based guidance with a visible retry message. The report prefers accepted AI-selected fields, with reviewed plain-language fallbacks for rejected, stale or unchanged fields. Original guidance and model, prompt version, input hash, output and failure reasons remain available. Readability still requires evaluation with nontechnical readers.

### Optional Pi-hole names (deferred future improvement)

Run Pi-hole separately. Configure `APP_PIHOLE_URL` with its private IP origin and
`APP_PIHOLE_PASSWORD_FILE` with a private UTF-8 application-password file outside the
repository. `APP_PIHOLE_PASSWORD` is an alternative; do not set both. Restart the backend,
then enable Pi-hole names in Settings. Prefer HTTPS with a trusted certificate;
certificate validation stays enabled. The connector uses Pi-hole v6's documented local
API, authenticates on the backend and logs out afterward. Credentials are not returned
to the browser or saved with reports. Setup errors are shown without disabling the app;
configured details do not imply a verified connection.

The [deferred setup guide](../../pihole-setup.md) includes a pinned Docker Compose
deployment, loopback-only admin access, an explicit home-only DNS profile, and rollback
steps. These files have been prepared but **not started or tested**. Pi-hole still needs
a suitable host/runtime and credentials; no router changes are made automatically.

Only names inside the authorised range are used. Expired leases are ignored; historical IP associations require a matching MAC address. Imported names retain their source and time and cannot mark a device online. Router-only DNS forwarding, absent DHCP names and stale records limit coverage. No Pi-hole installation or router configuration is performed automatically. See [Pi-hole API documentation](https://docs.pi-hole.net/api/).

## Configuration

The Settings page stores the allowed network, selected interface, raw XML retention, mDNS discovery and Pi-hole choice in local JSON. These environment variables are read when the server starts:

| Variable | Purpose | Default |
| --- | --- | --- |
| `APP_DATA_DIR` | Location for local settings and results | OS user data directory for `network-assessor` |
| `APP_NMAP_PATH` | Explicit Nmap executable path, if auto-detection fails | Auto-detect |
| `APP_ALLOWED_NETWORK` | Server-side private IPv4 scan scope when no saved scope is set | Detect an active private network |
| `APP_MAX_CONCURRENT_SCANS` | Simultaneous real scan job limit (1–8); Nmap processes remain bounded separately | `5` |
| `APP_AI_PROVIDER` | Local AI provider | `ollama` |
| `APP_AI_BASE_URL` | Ollama HTTP endpoint; must be loopback | `http://127.0.0.1:11434` |
| `APP_AI_MODEL` | Installed Ollama model name | `llama3.2:3b` |
| `APP_AI_TIMEOUT_SECONDS` | Maximum provider request time (1–300 seconds) | `60` |
| `APP_PIHOLE_URL` | Optional private IP origin of Pi-hole v6 | Unset |
| `APP_PIHOLE_PASSWORD` | Backend-only Pi-hole application password | Unset |
| `APP_PIHOLE_PASSWORD_FILE` | Alternative private UTF-8 password file, max 4 KiB; do not also set the password variable | Unset |

Use `python -m app doctor` to see the resolved data directory and whether Nmap can run. Use `python -m app serve --port <port>` to change the web port; the server accepts only `127.0.0.1` or `localhost` as its bind host. The VS Code Live Server shortcut is fixed to port 8765.

## Saved data and API

The app uses **local JSON only**; there is no SQLite database. By default, the data directory is outside this repository. Its main files are:

```text
<data-dir>/settings.json
<data-dir>/settings.previous.json              # after a settings update
<data-dir>/scans/<scan-id>/scan.json            # full result and explanations
<data-dir>/scans/<scan-id>/scan.previous.json   # previous revision, when available
<data-dir>/scans/<scan-id>/summary.json         # small history entry
<data-dir>/scans/<scan-id>/progress.json        # rebuildable polling cache
<data-dir>/scans/<scan-id>/terminal.json        # final status if primary hits size cap
<data-dir>/scans/<scan-id>/raw/*.xml            # only if raw retention is enabled
<data-dir>/scans/<scan-id>/guidance/*.json      # archived guidance snapshots
<data-dir>/scans/<scan-id>/annotations.json    # report title, checklist and later lookups
<data-dir>/scans/<scan-id>/annotations.previous.json # previous editable notes
<data-dir>/.trash/<trash-id>/                  # recoverable removed report folder
<data-dir>/.trash/<trash-id>/.removal-receipt.json # original ID and revision-bound Undo
<data-dir>/demo-runs/<run-id>.json              # saved fictional demo run
```

`GET /api/scans` lists saved scan summaries, and `GET /api/scans/{scan_id}` returns a compact scan status. `GET /api/live-scans/{scan_id}` returns the full live report. `POST /api/live-scans` starts a scan, `DELETE /api/live-scans/{scan_id}` requests cancellation, and the two report actions use `/refresh-guidance` and `/explanations` under that scan URL. `GET /api/status` reports scanner, AI, mDNS, storage, and active-scan status. Settings use `GET` and `PATCH /api/settings`.

During scanning/analysis, the UI polls `GET /api/live-scans/{scan_id}/progress` instead of
repeatedly downloading full evidence. It opens the full report after processing finishes.

`POST /api/live-scans/{scan_id}/retry-hosts` starts a new scan limited to eligible unfinished hosts and requires the saved revision. Archived guidance is available from `/api/live-scans/{scan_id}/guidance/{name}`. The `/history` page reopens saved live reports.

`PUT /api/live-scans/{scan_id}/action-checks` saves a valid action's review status on a
finished live report. It requires the session, CSRF token and expected annotation
revision; it does not update the original scan document.

`GET /api/reports` provides whole-library search and pagination with deletion
revision tokens. `POST /api/reports/delete` removes 1-24 explicitly selected,
finished live reports after session/CSRF, active-job and scan/notes revision checks.
`POST /api/reports/restore` restores acknowledged recovery UUIDs without overwriting
existing reports. Mixed batch outcomes are reported individually; no destructive
request is automatically retried. The existing scan `DELETE` endpoint is cancellation,
not report removal. See [the contracts and limits](../records/report-management-20261013.md).

Recovery archives remain on disk: 1,000 entries/2 GiB maximum, fail closed when full,
and no automatic purge. The immediate Undo action belongs to the open history page;
refresh/navigation may lose that button but not its archived files. **Recover deleted
reports** now lists authenticated recovery copies in bounded 24-item pages, with
revision-safe Restore after reload/navigation. Size measurement separates active
managed data and recovery copies; offline checksum export includes managed `.trash`
evidence and receipts. Shared nicknames/settings remain unchanged by report deletion.
See [the 14 October execution record](../records/ui-ux-implementation-20261014.md).

At 80% of the recovery count or byte limit, storage guidance warns to make a private
offline backup. Deleting more reports retains recovery copies and does not free
their disk space. This warning does not delete anything or add permanent removal.

Managed JSON reads and writes share a 20 MiB UTF-8 byte limit. An oversized write preserves the previous checkpoint and backup. At most three guidance snapshots stay inline; older snapshots, or snapshots that would exceed the document limit, move to separate JSON files with references in the report. Unusually large scan evidence can still hit the limit and is reported as incomplete rather than publishing an unreadable document. See [storage lifecycle planning](../../storage-lifecycle.md).

Final status can be saved separately when the primary report is full, preventing endless
analysis polling. Offline `python -m app storage` commands provide an audit, retention
preview and explicit recovery into a new report ID; stop the backend first. See the
[safe recovery instructions](../../storage-lifecycle.md). No automatic deletion is enabled.

The demo API provides `GET /api/demo-findings`, `POST /api/demo-runs`, and `GET /api/demo-runs/{run_id}`. These use fictional findings and do not invoke Nmap. Scan, settings, and demo-run changes require the local session and CSRF token.

Saved scan JSON can contain device addresses, hostnames, and optional raw Nmap XML. Review files before publishing them; the usual local preview data and `.env` files are ignored by Git, but a custom `APP_DATA_DIR` inside the repository may need its own ignore rule.

## Code layout

See the [current architecture review](../../architecture.md) for responsibilities and
remaining limitations, and [workspace organisation](../../workspace.md) for cleanup,
recoverable archives and the one-command check runner. Historical build notes and the
old UI screenshot live under `docs/archive/` and `docs/reference/`, not in runtime code.

| Location | Responsibility |
| --- | --- |
| `app/main.py`, `app/cli.py`, `app/config.py` | Web app assembly, startup, environment configuration, and diagnostics |
| `app/api/`, `app/security/` | Routes, local sessions, CSRF checks, and scan scope validation |
| `app/scanner/`, `app/jobs/` | Nmap commands, process handling, XML parsing, mDNS, scan progress, and cancellation |
| `app/risk/`, `app/profiling/` | Deterministic findings, guidance refresh, and conservative device hints |
| `app/explanations/` | Ollama integration, reviewed wording, validation, and fallback |
| `app/storage/`, `app/schemas/` | JSON persistence and validated data models |
| `app/templates/`, `app/static/` | Dashboard, report, settings, styles, and browser scripts |
| `app/demo/` | Fictional demonstration data and saved demo runs |
| `tests/`, `docs/` | Automated checks, implementation decisions, and test history |

The live pages are `dashboard.html` (`/`), `scan.html` (`/scans/{scan_id}`), `settings.html` (`/settings`) and `history.html` (`/history`). `base.html` is the shared settings/history layout. Templates and static files are explicitly included in the installable package. An older standalone prototype can be recovered from Git checkpoint `b9c3242` if needed.

## Testing and current limits

Install development dependencies with `python -m pip install -e ".[dev]"`. Run offline Python checks from the project root:

For all offline Python/JavaScript/lint checks together, run `python scripts/check.py`.
Run artifacts stay in `.test-artifacts/`.

After installing Playwright engines, use
`python scripts/check.py --browser-only --browser-engines chromium,firefox`
to run the synthetic browser suite separately.
The CVE, library and workflow fixtures select the actual named engine. CI retains
four OS/Python offline/package combinations and twelve OS/Python/browser combinations;
`--ci-artifacts` exports bounded, token-redacted synthetic failure diagnostics to
`.test-artifacts/ci-reports/` only. Never upload the rest of `.test-artifacts/`.
See [the improvements record](../records/improvements-20261018.md) for actual local
verification and remaining hosted/human checks.

`python -B -m scripts.benchmark_library` creates fresh synthetic 32/600-report
libraries and records cold/warm reads, concurrent edit/search timing and event-loop
responsiveness. It never reads the normal data directory or starts scans. The
rebuildable recent-report cache remains bounded; search still examines the library.

```powershell
.\.venv\Scripts\python.exe -m pytest -m "not live_lab and not live_provider and not browser"
```

On Windows, if pytest cannot use its default temporary directory, pass a short, unique path inside the workspace with `--basetemp`. JavaScript checks require Node.js:

```powershell
node tests/dashboard_ui.test.mjs
node tests/report_ui.test.mjs
node tests/device_components_ui.test.mjs
node tests/live_server_bridge.test.mjs
```

See [testing notes](../../testing.md) for current results and commands. The real Ollama test requires `RUN_LIVE_OLLAMA=1`; the browser workflow requires `RUN_BROWSER_TESTS=1` and uses synthetic scanner/provider responses. [Evaluation instructions](../../evaluation.md) cover the remaining Ubuntu lab validation and nontechnical-reader study.

Current limits include selected-port coverage in Light mode, no packet sniffing, no credential or exploit checks, no scheduled scans, no independent vulnerability validation, and no completed nontechnical-user study. Deep mode broadens port coverage but still cannot prove that a device or network is secure. Live validation on the intended Ubuntu reference environment remains outstanding.
