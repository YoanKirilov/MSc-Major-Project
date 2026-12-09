# GitHub workflow

[Project home](../README.md) · [Contributing](CONTRIBUTING.md)

[`workflows/checks.yml`](workflows/checks.yml) runs checks on pushes, pull requests
and manual dispatch.

| Job | Coverage |
| --- | --- |
| `offline` | Ubuntu/Windows and Python 3.12/3.14; offline checks and installed-package verification |
| `test` | The same OS/Python combinations with Chromium, Firefox and WebKit; synthetic browser workflows |
| `security` | Isolated dependency, static and offline secret checks |

Actions upload the explicitly selected redacted synthetic report directory with
seven-day retention. The workflow has read-only repository permissions. Live scans
and participant studies are separate from these CI jobs.

Read each run's actual result and diagnostics. A workflow or badge does not mean
every run passed, and historical local results do not replace CI.
