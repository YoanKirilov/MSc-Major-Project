# NetGuard documentation

Choose a route below. Desktop startup guidance was updated on 9 December 2026;
dated source, test and research records retain their original scope.

## Run and understand the product

| I want to… | Read |
| --- | --- |
| Install and start the app | [Getting started](getting-started.md) |
| Open from the Windows desktop, close or troubleshoot startup | [Desktop launcher](getting-started.md#open-without-a-terminal) |
| Follow a scan into a readable report | [System workflow](system-workflow.md) |
| Understand components and resource sharing | [Architecture](architecture-current.md) |
| Find the code for a feature | [Application source guide](../app/README.md) |
| Understand the main trade-offs | [Design decisions](decisions.md) |
| Find a folder or distinguish code from evidence | [Repository map](repository-layout.md) |

## Use the reference guides

| Subject | Guide |
| --- | --- |
| Authenticated endpoints | [API reference](api-reference.md) |
| Report storage, retention and recovery | [Storage lifecycle](storage-lifecycle.md) |
| Private backup and restoration | [Storage backups](storage-backups.md) |
| Optional CVE research and matching limits | [CVE references](cve-references.md) |
| Interface and accessibility contracts | [UI components](ui-components.md) |

## Develop and verify

| Subject | Guide |
| --- | --- |
| Find and run the test suites | [Tests](../tests/README.md) and [testing commands](testing.md) |
| Find a maintenance/check script | [Scripts](../scripts/README.md) |
| Package, dependency and security gates | [Release checks](release-checks.md) |
| Development environments and handoff | [Workspace](workspace.md) |
| Quality controls | [Quality plan](quality-plan.md) and [traceability](quality-traceability.md) |
| Recorded delivery and verification state | [Implementation](implementation-status.md) and [verification](verification-status.md) |
| CI and contributing | [GitHub workflow guide](../.github/README.md) and [contribution guide](../.github/CONTRIBUTING.md) |

## Evaluate the project

- [Evaluation overview](evaluation.md): technical coverage, interpretation and remaining evidence.
- [Controlled evaluation](controlled-evaluation.md): separate raw, fixed and validated AI conditions.
- [Reader-session protocol](evaluation-session.md): consent, tasks and scoring.
- [Evaluation templates](evaluation/templates/README.md): lab expectations and empty result sheets.
- [Local model comparison](model-comparison-20261103.md): the recorded workload, timings and limits.

Prepared views and passing automated checks are different from reader results.
Keep actual observations, synthetic fixtures and documentation comparisons clearly identified.

## Historical material

The [archive index](archive/README.md) separates dated development records from
superseded guide snapshots. The [29 October implementation brief](archive/records/literature-alignment-implementation-20261029.md)
is retained there with its original acceptance state.

The older [architecture entry point](architecture.md) remains available for existing
bookmarks. Historical plans, test totals and runtime statements apply to their
recorded version; moving a file does not change its evidence.
