# Project scripts

[Project home](../README.md) · [Testing](../docs/testing.md) ·
[Release checks](../docs/release-checks.md)

Run scripts from the project root in the environment described by the linked guide.
Artifacts normally belong in the ignored `.test-artifacts/` directory.

## Check and package

| Script | Purpose |
| --- | --- |
| [`check.py`](check.py) | Combined offline checks and explicit browser/model selections |
| [`check_package.py`](check_package.py) | Build and verify an installed wheel in an isolated environment |
| [`verify_package.py`](verify_package.py) | Installed-wheel assertions used by the package check |
| [`check_security.py`](check_security.py) | Dependency, static and offline secret checks |
| [`bootstrap_trust.py`](bootstrap_trust.py) | Hash-verified trust bootstrap for the documented environments |

## Evaluate and inspect

| Script | Purpose |
| --- | --- |
| [`prepare_evaluation.py`](prepare_evaluation.py) | Prepare separate reading conditions from synthetic scenarios |
| [`check_lab_report.py`](check_lab_report.py) | Compare saved observations with independent expectations; does not start a scan |
| [`audit_live_review.py`](audit_live_review.py) | Read-only replay and wording audit of an explicit artifact folder |
| [`benchmark_history.py`](benchmark_history.py) | Synthetic history search measurements |
| [`benchmark_library.py`](benchmark_library.py) | Synthetic library measurements |

## Explicit operational tools

| Script | Purpose and boundary |
| --- | --- |
| [`live_review.py`](live_review.py) | Opt-in real Light/Deep verification with authorised scope and an isolated store |
| [`check_restore.py`](check_restore.py) | Restore drill using a copy of an explicitly selected report |
| [`check_windows_disconnects.py`](check_windows_disconnects.py) | Loopback-only process/disconnection diagnostic |
| [`create_desktop_shortcut.ps1`](create_desktop_shortcut.ps1) | Create the current user's NetGuard desktop shortcut after initial setup |
| [`clean_workspace.ps1`](clean_workspace.ps1) | Preview its narrow cleanup targets; `-Apply` is a separate action |

For one-time shortcut creation, run `.\scripts\create_desktop_shortcut.ps1`
from the configured project root. See [desktop startup](../docs/getting-started.md#open-without-a-terminal)
for its requirements and the project-folder alternative.

The [evaluation guide](../docs/controlled-evaluation.md) and
[backup guide](../docs/storage-backups.md) explain their inputs. Review the documented
scope before running an operational tool against real data or devices.
