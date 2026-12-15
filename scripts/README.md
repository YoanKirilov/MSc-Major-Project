# Project scripts

[Setup](../README.md#set-up-on-windows) · [Tests and recorded results](../tests/README.md)

Run these scripts from the project root. The test scripts use the development environment described in the testing README. Check outputs normally go under `.test-artifacts/`.

| Script | Purpose |
| --- | --- |
| [check.py](check.py) | Runs offline checks with explicit options for synthetic browser workflows and local model checks. |
| [check_package.py](check_package.py) and [verify_package.py](verify_package.py) | Build and test a fresh installed wheel. |
| [check_security.py](check_security.py) and [bootstrap_trust.py](bootstrap_trust.py) | Run dependency and source checks and prepare verified trust dependencies. |
| [prepare_evaluation.py](prepare_evaluation.py) | Builds separate reading views from prepared scenarios. |
| [check_lab_report.py](check_lab_report.py) and [audit_live_review.py](audit_live_review.py) | Compare saved observations with supplied expectations or inspect retained scan and wording records. |
| [benchmark_history.py](benchmark_history.py) and [benchmark_library.py](benchmark_library.py) | Measure saved history or library operations on prepared data. |
| [check_restore.py](check_restore.py) | Checks restoration using a copy of a selected saved report. |
| [check_windows_disconnects.py](check_windows_disconnects.py) | Checks loopback process and disconnection handling. |
| [create_desktop_shortcut.ps1](create_desktop_shortcut.ps1) | Adds the Windows desktop shortcut after setup. Run `.\scripts\create_desktop_shortcut.ps1` from the project root. |
| [live_review.py](live_review.py) | Runs an explicit Light and Deep verification on authorised targets with an isolated report store. |
| [clean_workspace.ps1](clean_workspace.ps1) | Previews cleanup targets. Passing `-Apply` carries out the cleanup. |

The final report describes the test runner in Section 8.1 and records verification evidence in Appendix E. Appendix F describes the separate comparison with Nmap and Nikto.
