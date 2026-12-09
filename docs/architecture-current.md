# Current architecture

Desktop startup updated 9 December 2026; the network-verification discussion below
retains its 29 October scope. Read [the workflow](system-workflow.md) for the
user-to-report process and [verification status](verification-status.md) for measured outcomes.

## Component responsibilities

| Area | Responsibility |
| --- | --- |
| `app/launcher.py`, `app/launcher_tray.py`, `app/launcher_runtime.py`, `app/launcher_control.py` | Background Windows startup, notification controls, owned backend lifecycle and credential-free duplicate-open requests |
| `app/cli.py`, `app/main.py`, `app/config.py` | Start the loopback app, own its data folder, configure services |
| `app/process_options.py` | Hide console windows for captured Windows helper processes |
| `app/api/` | Authenticated/validated scan, report, settings, inventory and annotation boundaries |
| `app/jobs/` | Admission, durable start receipts, probe queues, cancellation, analysis and saved transitions |
| `app/scanner/` | Bounded Nmap commands/processes, parsing, fresh network observations and optional collectors |
| `app/risk/` | Deterministic selected rules and evidence-based SMB interpretation |
| `app/profiling/` | Qualified device-type hints; unknown/conflicting identities remain unresolved |
| `app/explanations/` | Loopback Ollama, reviewed alternatives, validation, plain display and provenance |
| `app/storage/`, `app/schemas/` | Validated JSON, locks/revisions, recovery, projections and data contracts |
| `app/templates/`, `app/static/` | Browser setup/progress/report/history/device/settings interfaces |
| `scripts/`, `tests/` | Verification, package/security gates, isolated evaluation preparation and regressions |

## Desktop startup

On Windows, the shortcut and `Start NetGuard.cmd` use `pythonw.exe -m app.launcher`.
Tk runs a hidden GUI event loop during normal Windows startup, with a native
notification icon providing Open, Setup help and Close actions; a worker thread
runs Uvicorn. The same GUI thread handles native icon callbacks and window controls.
An error or `--window` exposes the recovery window; other platforms retain visible
controls. The launcher reserves a
loopback socket and passes the selected port through the same application configuration
used for session/origin validation. It opens the bootstrap session only after server
startup. The private URL stays in memory rather than duplicate-open files or access logs.

A per-store launcher lock and bounded local open/acknowledgement messages return
repeated launches to the original process, which reopens the browser without
showing its hidden window. The backend's existing instance lock still
protects the report store. A separately started backend is preserved; closing the
desktop window only shuts down a backend that window owns. Normal shutdown stops
active work and retains completed saved evidence.

The launcher does not install components, start scans or change collection profiles.
Its [operating guide](getting-started.md#open-without-a-terminal) distinguishes
first-time setup from everyday startup.

## Ownership and concurrency

An OS instance lock gives one backend ownership of each data folder. Two backends
must not independently write the same store. Parallel scans instead use independent
job IDs/folders within one supervisor. Default admission is five jobs; two host
probe slots and one model-analysis slot bound resource use separately. Nicknames
are shared through the store; revisions prevent stale tabs from overwriting edits.

Scan-start receipts identify explicit intentions before work is accepted. Unknown
POST outcomes recover through authenticated reads, not automatic write replay.
Browser polling and page generations cannot cancel accepted work just by navigating.

## Network verification in the 29 October source

Fresh full Nmap binding remains required before probe/stage boundaries. During
running Windows work, fresh OS address/profile/default-route facts are compared
with the authorised connection. The two read types have separate generations and
in-flight sharing keys: an OS-only read cannot satisfy a full-binding waiter.
Completed observations are not reused as cached authorisation. Failures, changes
and excessive monitoring delay latch a stop. Other/legacy contexts retain full checks.
This reduces repeated enumeration during monitoring; it is not proof that every
possible Windows/Nmap timeout is eliminated. Live validation is outstanding.

The attempted-device aggregate increments only at the first guarded attempt;
retries do not count a device twice. Textual build identity normalises CRLF/LF,
while actual code/content changes still invalidate freshness. Existing saved
evidence is not rewritten to correct old counters or change historical outcomes.

## Storage and evidence

JSON remains authoritative. Reads and writes have a consistent 20 MiB document
boundary, atomic replacement, locks, revisions and recovery checkpoints. Guidance
snapshots and caches are bounded. Search projections are rebuildable, not a database.
Scan evidence and editable annotations are separate. Backups use new folders and
checksums; retention is a preview and deletion/Undo is not secure erasure.

## AI and references

Nmap observes; deterministic rules interpret selected evidence; Ollama selects
reviewed wording. Structured validity is not treated as factual proof by itself.
Reports retain model, prompt, input hash, output and fallback provenance. The normal
UI combines accepted model fields with reviewed editorial fallbacks; an AI-only
study needs the separate [controlled views](controlled-evaluation.md).

CVE lookup is explicit bounded NVD research using supported product identities,
with related cases separated from recorded-version references. It does not fetch
arbitrary device links or turn a reference into a confirmed vulnerability.

## Current limits

No botnet/traffic classifier, credential testing, complete firmware audit, automatic
blocking, SQLite migration or deployed Pi-hole evaluation is included. Reader/real
assistive-technology and representative lab evidence remain separate work. The
deferred WebKit navigation issue is not fixed by these changes.

Historical architecture statements are preserved in the [archive](archive/README.md).
