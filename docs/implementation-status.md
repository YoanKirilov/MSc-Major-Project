# Current implementation status

Desktop-launcher update 9 December 2026. This describes source delivery, not release
approval. Earlier implementation entries and outstanding acceptance work below
retain their recorded 29 October scope. The [recorded implementation brief](archive/records/literature-alignment-implementation-20261029.md)
contains acceptance criteria; [verification status](verification-status.md) records evidence.

| Area | Delivery state | Remaining work |
| --- | --- | --- |
| Windows desktop launcher | Implemented 9 December; local startup, reopen, shutdown and installed-package checks passed | Initial installation remains separate; home-user evaluation and installer packaging |
| Light/Deep collection, rules and saved evidence | Implemented | Representative controlled lab/IoT evaluation |
| Parallel jobs, refresh recovery, revision-safe labels/notes | Implemented | Retain regressions and broader load measurements |
| Local reviewed Ollama wording and CVE research | Implemented | Reader benefit/AI baseline comparison |
| Attempt count before a blocked probe | Corrected in 29 October source | Final frozen-source acceptance |
| Windows connection monitor/full binding separation | Implemented; focused tests passed | New authorised live reliability validation |
| Formatting-only build warnings | CRLF/LF normalisation implemented | Final package acceptance |
| Incomplete-report recovery layout | Implemented in source | Changed Chromium/Firefox acceptance pending |
| Original/fixed/Ollama study views | Generator implemented; five actual model views generated | Independent page review, participant evaluation |
| Lab expectations/evidence checker and tool rubric | Implemented/prepared | Real independent configurations and measured comparisons |
| Retention | Bounded files, preview, backup and recoverable deletion | Automatic expiry/secure erasure not implemented |

## Desktop startup delivered 9 December 2026

The shortcut and project-folder launcher remove the everyday terminal step. The
launcher opens the authenticated browser session without a separate visible window
during normal Windows startup, reuses the running instance on repeat opens, and
provides explicit shutdown through its notification icon. Errors or `--window`
retain the visible recovery controls. It preserves separately started
backends and the existing report store. Setup still requires Python/Tcl/Tk, the
application dependencies, Nmap/Npcap and the installed Ollama model for AI wording.
No installer, automatic component download or measured home-user benefit is claimed.
See [operating instructions](getting-started.md#open-without-a-terminal) and
[revision-specific verification](verification-status.md#desktop-launcher-9-december-2026).

## Earlier pending acceptance: 29 October scope

The 29 October implementation session was interrupted. A background offline gate finished,
but the complete final browser/package/live acceptance has not been completed.
Do not equate prepared materials, generated model views or old scan passes with
completed research. Actual reader responses, consent/recruitment, comparator outcomes
and live Ubuntu/representative IoT validation are still outstanding.

## Deferred or outside the agreed scope

- WebKit navigation investigation, as requested by the owner.
- Pi-hole deployment/name-import evaluation; no Pi-hole VS Code task or Settings control.
- Botnet monitoring, password attacks, automatic isolation, ML traffic classification.
- SQLite or another database migration.

The only VS Code task is **NetGuard: Start backend**. A leftover verification
backend was stopped on 28 October and fresh startup was checked without scans.
That is dated startup evidence, not a promise that a backend is currently running.

The [archive](archive/README.md) preserves earlier implementation plans, outcomes
and complete previous versions of this status page.
