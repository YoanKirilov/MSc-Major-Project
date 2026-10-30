# Documentation guide

Updated 29 October 2026. Read the current guides below; dated development records
are preserved in the archive and are not current operating instructions.

## Recommended reading order

1. [System workflow](system-workflow.md): start a scan, collect evidence, apply rules,
   prepare wording and present a report. Best starting point for explaining the project.
2. [Current architecture](architecture-current.md): components, concurrency and data ownership.
3. [Design decisions](decisions.md): reasons for the main engineering choices.
4. [Implementation status](implementation-status.md): delivered, unfinished and deferred work.
5. [Verification status](verification-status.md): which checks actually ran and their limits.
6. [Quality plan](quality-plan.md) and [traceability](quality-traceability.md): development
   controls and the connection between requirements, code and evidence.
7. [Evaluation](evaluation.md): what remains to establish technical accuracy and usability.

## Practical guides

| Need | Guide |
| --- | --- |
| Install/start/use NetGuard | [Project README](../README.md) |
| Run regression tests | [Testing](testing.md) |
| Package/security/release gates | [Release checks](release-checks.md) |
| Prepare comparable reading views and lab checks | [Controlled evaluation](controlled-evaluation.md) |
| Conduct/scoring reader sessions | [Reader-session protocol](evaluation-session.md) |
| Understand CVE matching and its limits | [CVE references](cve-references.md) |
| Understand authenticated endpoints | [Core API reference](api-reference.md) |
| Save, retain, recover or migrate JSON | [Storage lifecycle](storage-lifecycle.md) |
| Export/restore private backups | [Storage backups](storage-backups.md) |
| Understand UI/accessibility contracts | [UI components](ui-components.md) |
| Understand workspace/environments | [Workspace](workspace.md) |
| Review the active implementation brief | [29 October plan](literature-alignment-implementation-20261029.md) |
| Explore optional Pi-hole later | [Deferred proposal](pihole-setup.md) |

## Evaluation templates

- [Lab expectations](lab-expectations-template.json): replace the example and record independent ground truth.
- [Tool comparison](tool-comparison-template.csv): empty, not measured competitor outcomes.
- [Reader results](evaluation-results-template.csv) and [inclusive UI tasks](evaluation-ui-tasks-template.csv).
- The preparation script creates a separate header-only result sheet beside each reading kit.

## Historical evidence

The [archive index](archive/README.md) lists every archived record and guide snapshot.
The older [architecture entry point](architecture.md) remains available for existing bookmarks.
Old plans may describe rejected or already completed ideas. Old passes apply to their
recorded source/environment; they do not validate subsequent edits. Preserve failures
as well as successes. Use verification status to distinguish implementation,
automated checks, actual scans, participant research and release approval.
