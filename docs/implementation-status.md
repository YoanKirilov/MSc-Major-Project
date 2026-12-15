# Current implementation status

Desktop-launcher update: 9 December 2026. The earlier entries summarise the [29 October 2026 implementation brief](archive/records/literature-alignment-implementation-20261029.md). See [verification status](verification-status.md) for results by date and version.

## Desktop startup delivered 9 December 2026

The shortcut opens the browser and reuses a running instance. The notification icon closes the backend it started. Startup errors and `--window` show the recovery controls.

Local checks covered startup, reopening, shutdown and a fresh package installation. A new computer still needs [initial setup](getting-started.md#open-without-a-terminal). The checks did not measure whether home users found startup easier. See the [background startup results](verification-status.md#background-startup-9-december-2026).

## Earlier pending acceptance: 29 October scope

On 28 October 2026, the test backend was stopped and startup was checked again without running a scan.

| Area | Implemented | Still to check at that point |
| --- | --- | --- |
| Light and Deep | Device checks, fixed rules and saved evidence | Accuracy on a representative set of devices |
| Jobs and edits | Parallel jobs, refresh recovery and revision checks | Behaviour under heavier loads |
| Network monitoring | Separate Windows connection checks and Nmap adapter checks | Reliability during live scans |
| Counts and build warnings | On 29 October 2026, the count moved to the first attempt and the build check began ignoring line-ending changes | Final build and package checks |
| Incomplete reports | Shorter recovery messages | Chromium and Firefox layouts |
| Explanations and CVEs | Reviewed local wording and optional lookups | Reader understanding with and without AI |
| Evaluation | Original, fixed and model views, five generated model examples and a lab checklist | Independent review, reader sessions and matched comparisons |
| Storage | Size limits, backups, retention preview and undo | No automatic expiry or secure erasure |

The 29 October 2026 session was interrupted. The offline run finished, but the full browser, package and live checks were still incomplete. Later passes apply to their own builds. The [archive](archive/README.md) keeps the original records.

## Deferred or outside the agreed scope

- WebKit navigation investigation and Pi-hole deployment testing.
- Botnet monitoring, password attacks, automatic isolation and traffic classification.
- Migration from JSON to a database.
