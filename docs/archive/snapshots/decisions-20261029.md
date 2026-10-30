# Implementation decisions

> Historical record. Its plans, counts and runtime statements apply to the recorded revision, not the current release. See the [documentation guide](../../README.md) and [current verification status](../../verification-status.md).


- 6 October 2026: every full report-note snapshot is projected in place through
  `notes.mjs`; older delayed replies cannot regress revision or visible editable
  fields, including after a failed read. Keep evidence, filters, selection, focus
  and expanded device cards separate from mutable notes. Note storage errors are
  mapped consistently, without resetting corruption or replaying writes.
- Five-job admission counts unique IDs across scan and analysis tasks, including
  saved-report AI retries. An already-admitted scan's automatic AI phase is not a
  second admission. Excess retries leave saved state untouched and get inline
  retryable feedback, not a popup or automatic POST.
- Your review progress counts all unique actions in the saved report, not duplicated
  controls, checked hosts or safety. New reports do not inherit statuses. Conservative
  comparison reasons are made specific without adding IP-only identity matching.
- Synthetic history timing is a baseline, not a load guarantee. Keep bounded JSON
  projections and defer index/database changes until measurements justify them.
  Real reader/phone/Ubuntu protocols are updated but not labelled completed.

- 1 October 2026, network recovery: correct IPv6-first Windows gateway parsing and
  keep manual scope semantics explicit. Add optional request scope pinning and ask
  permission on each automatic scan, rather than treating a CIDR as network identity.
  Distinguish mDNS adapter diagnostics and AI readiness states. Correct the owner's
  current saved range through the locked settings API with a backup; leave existing
  reports unchanged. The running backend still needs restart to load changed Python.

- 1 October 2026: use an instance-local, thread-protected compact library cache instead
  of a persistent JSON search index. File fingerprints invalidate scan/terminal data;
  titles/nicknames remain fresh reads. Keep warnings outside filtered result counts.
  Preserve manually entered Deep targets across picker refreshes and display uncertainty.
  Defer live Light/Sony Deep retests while the active network is the unauthorised
  ANGLIA.LOCAL network; synthetic and loopback Ollama tests remain in scope.

- 30 September 2026: defer Pi-hole deployment and live evaluation to the dissertation's
  future-improvements section. Retain the inactive prepared connector and tests; do not
  imply that names in current reports came from Pi-hole.
- Report UI fixes preserve scan facts: stack unfinished-check notes, show addresses on
  comparison cards, and show name-lookup outcomes directly without replacing saved
  identity. A UI-contract check warns about stale backends before a new scan but must
  not prevent reconnecting to an already running job.

- A missing current mDNS reply must not silently erase all recognition of a previously
  observed device, but an old label must not be presented as freshly confirmed. Reuse
  recent direct name observations only with the same scope and nonduplicated MAC,
  retaining the original timestamp/report and an explicit historical display label.
  Do not refresh cached-name age by copying, match only by IP, overwrite fresh labels,
  or use historical names as new device-type evidence. The first naming regression
  comparison showed missing TV advertisements, not a name-removal rule.

- Follow-up review: separate pure observation formatting from network collectors and
  optional enrichment scheduling from the supervisor lifecycle. Keep source failures
  isolated and distinguish collection errors from timeouts. History port selections
  must be explicitly present in both reports; guessed service labels cannot strengthen
  device classification. Verified by failing-then-passing regression cases and a full
  240-test Python rerun; see `testing.md` for precise boundaries.

- Richer Light/Deep details share one bounded post-Nmap collector stage. No full UDP
  sweep, packet capture, credentials or additional Deep targets are introduced. HTTP
  and UPnP requests stay on the observed device IP, do not inherit proxies and never
  disable certificate checks. Selective NetBIOS replaces Deep's blanket `nbstat` script
  so only the computer name, not raw output that may contain usernames, is saved.
- Device-reported metadata is not a security finding. Classification must not count an
  advertised hostname and its matching advertisement as two independent sources, nor
  use a closed port as service evidence. History comparison requires matching MAC and
  scope, and equivalent completed checks before describing changed open services.
- September 25 richer-detail verification: 232 Python tests, 16 JavaScript tests,
  browser, local Ollama and installed-wheel checks passed. Prior "untested" entries
  below describe earlier stages; actual Pi-hole deployment/queries and live testing of
  the new collectors remain pending.

- September 25 audit: default-route network selection must not fall back to virtual
  adapters. Saved-scope mismatches require an explicit matching interface before scanning.
- Progress is a small authenticated endpoint backed by a rebuildable cache. Host checks
  use two workers across all jobs and a 30-minute stage limit; unfinished checks stay visible.
- A revision-bound terminal sidecar prevents a full report from remaining stuck in analysis.
  Maintenance recovery creates a separate report; audit and retention preview never delete data.
- Prompt 4.2.0 adds field-level rejection reasons. Pi-hole source failures are independent,
  discovery identity is preserved, and classification is refreshed after enrichment.
- Real network validation is deferred until the user is at home on an authorised network.

- The live UI has a single asset tree under `app/templates/` and `app/static/`. The obsolete standalone prototype is removed, while supported demo APIs and fixtures remain. Demo routes live in `app/api/demo.py`; shared route authentication lives in `app/api/dependencies.py`. The unused OpenAI SDK dependency is removed; Ollama continues to use the existing local HTTP client.

- Runtime persistence uses local UTF-8 JSON files only; no database or ORM is included. Per-scan file locks, unique atomic temporary files, revision checks, and previous-revision backups protect concurrent updates.
- The current development environment is Windows with Python 3.14.2. The specification's reference environment is Ubuntu with Python 3.12, so live Linux route and Nmap checks remain pending.
- Nmap and Ollama are optional at startup. Demo and offline explanation tests do not require either external prerequisite.
- AI prepares the report overview and wording for all deterministic findings. Requests use a loopback Ollama endpoint and selected structured facts without network identifiers or raw output. Every accepted sentence is tied to reviewed alternatives; evidence, severity and rule-based actions stay authoritative. Original wording remains accessible.
- The web server is loopback-only. A bootstrap URL creates an expiring HTTP-only session; state-changing API calls also require an Origin check and CSRF token. The allowed scan network is server-owned and cannot be widened by a request.
- Collection saves its outcome before AI preparation. The visible job stays running through analysis; both dashboard and report page wait for it. New saved results, including empty and failed collections, enter analysis unless cancelled or the evidence size limit prevents further report updates. An unavailable model opens factual results with a visible retry message. The legacy `ai_enabled` setting is no longer a gate.
- AI uses batches of six with two attempts per batch and a 15-minute overall deadline including queue time. Accepted batches are checkpointed and reused. There is no 24-finding cutoff or lifetime request counter gate. A retry uses saved evidence and does not run Nmap.
- Optional mDNS discovery remains limited to the authorised IPv4 interface and eight unique hosts. The device table distinguishes advertisements, discovery responses and service responses. Names have source, timestamp, confidence and conflict metadata. Optional Pi-hole v6 names are read on the backend using credentials from an environment variable or a private password file and never establish reachability.
- Pi-hole deployment is separate and opt-in: loopback-only administration by default, explicit home-only DNS publishing, no DHCP or automatic restart. Configuration status is not a successful connection check. The setup extension and updated dependency pins are untested pending the user's permission to resume checks; see `pihole-setup.md`.
- A host receives at most two attempts. Light Nmap/process deadlines are 180/210 seconds; Deep deadlines stay 900/960 seconds. Failure causes and attempt counts are stored. Retry unfinished checks creates a new scan of only eligible addresses, validated against the current authorised scope.
- Managed JSON reads and writes have the same 20 MiB UTF-8 byte limit, checked before replacing any checkpoint or backup. Guidance snapshots beyond three inline entries, or which would exceed that limit, are archived as referenced JSON files. Larger primary evidence is rejected explicitly and prior checkpoints stay readable.
- Saved reports can be reopened through `/history`. Storage retention/migration planning and the evaluation protocol are documented separately; no automatic deletion is enabled. Ubuntu lab and human-reader evaluation require the actual environment and participants.
