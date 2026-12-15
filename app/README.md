# Application source

[Project home and setup](../README.md) · [Tests and evaluation](../tests/README.md)

NetGuard runs a local FastAPI backend with a browser interface. It checks the session and authorised scope before creating a job, collects observations through Nmap, and saves coverage and findings to JSON. Fixed rules set the priorities and actions. Ollama can select reviewed wording for the same findings.

| Area | Role | Source |
| --- | --- | --- |
| Startup | CLI, application routes, configuration and Windows launcher | [cli.py](cli.py), [main.py](main.py), [config.py](config.py), [launcher.py](launcher.py), [launcher_tray.py](launcher_tray.py) |
| Requests | Local session, permitted private IPv4 range and scan lifecycle | [session.py](security/session.py), [scope.py](security/scope.py), [scans.py](api/scans.py) |
| Jobs | Admission, scanner and model capacity, progress and cancellation | [supervisor.py](jobs/supervisor.py), [scheduling.py](jobs/scheduling.py) |
| Evidence | Light and Deep profile definitions, Nmap process handling and validated XML parsing | [commands.py](scanner/commands.py), [runner.py](scanner/runner.py), [parser.py](scanner/parser.py) |
| Findings and wording | Rule matches and practical actions, then model validation and fallback guidance | [engine.py](risk/engine.py), [catalogue.py](risk/catalogue.py), [service.py](explanations/service.py), [validation.py](explanations/validation.py) |
| Reports and devices | Local JSON, personal notes, saved observations, historical comparisons and report export | [json_store.py](storage/json_store.py), [annotations.py](storage/annotations.py), [device_inventory.py](storage/device_inventory.py), [comparisons.py](storage/comparisons.py), [report_export.py](api/report_export.py) |
| CVE references | Optional research on selected software with version and evidence limits | [cves.py](api/cves.py), [cve_versions.py](scanner/cve_versions.py) |
| Interface | Scan setup and progress, reports, My devices, Settings and contextual help | [Templates](templates/), [JavaScript](static/js/), [Styles](static/css/), [word-help.mjs](static/js/word-help.mjs) |

The desktop launcher starts a loopback backend and reopens its browser session on subsequent launches. The notification icon can close the backend started by the launcher. [Runtime](launcher_runtime.py) · [Duplicate launch control](launcher_control.py)

The final report’s design and implementation are in Chapters 6–7. Slide 3 of the presentation illustrates the path from an HTTP observation to a finding and an owner action.
