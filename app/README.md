# Application source

[Project home](../README.md) · [Workflow](../docs/system-workflow.md) ·
[Architecture](../docs/architecture-current.md)

Collection, assessment, explanation and display have separate responsibilities.
Nmap observations and fixed priorities remain available independently of model wording.

| Area | Responsibility | Useful entry points |
| --- | --- | --- |
| Desktop startup | Background Windows startup, notification controls, owned backend and duplicate-open coordination | [`launcher.py`](launcher.py), [`launcher_tray.py`](launcher_tray.py), [`launcher_runtime.py`](launcher_runtime.py), [`launcher_control.py`](launcher_control.py) |
| Entry points | CLI, startup and page routing | [`cli.py`](cli.py), [`main.py`](main.py), [`config.py`](config.py) |
| API | Session-protected scans, settings, reports and device operations | [`api/scans.py`](api/scans.py), [`api/devices.py`](api/devices.py), [`api/report_export.py`](api/report_export.py) |
| Jobs | Admission, bounded execution, progress and cancellation | [`jobs/supervisor.py`](jobs/supervisor.py), [`jobs/scheduling.py`](jobs/scheduling.py) |
| Scanner | Nmap arguments, process control, parsing and qualified observations | [`scanner/commands.py`](scanner/commands.py), [`scanner/runner.py`](scanner/runner.py), [`scanner/parser.py`](scanner/parser.py) |
| Assessment | Evidence gates, rules and SMB interpretation | [`risk/engine.py`](risk/engine.py), [`risk/catalogue.py`](risk/catalogue.py), [`risk/smb.py`](risk/smb.py) |
| Explanations | Local provider, reviewed alternatives and fallback | [`explanations/service.py`](explanations/service.py), [`explanations/format.py`](explanations/format.py), [`explanations/validation.py`](explanations/validation.py) |
| Storage | JSON updates, annotations, inventory and recovery | [`storage/json_store.py`](storage/json_store.py), [`storage/device_inventory.py`](storage/device_inventory.py), [`storage/annotations.py`](storage/annotations.py) |
| Data contracts | Validated scan, settings and CVE models | [`schemas/scan.py`](schemas/scan.py), [`schemas/settings.py`](schemas/settings.py) |
| Request safety | Local sessions, scope and response headers | [`security/session.py`](security/session.py), [`security/scope.py`](security/scope.py), [`security/headers.py`](security/headers.py) |
| Device hints | Qualified category and observation history | [`profiling/classifier.py`](profiling/classifier.py), [`profiling/history.py`](profiling/history.py) |
| Interface | Templates, CSS and browser modules | [`templates/`](templates/), [`static/js/`](static/js/), [`static/css/`](static/css/) |
| Prepared examples | Bundled scenarios and evaluation support | [`demo/`](demo/) |

## Find a feature

- **Desktop startup and shutdown:** `launcher.py`, `launcher_tray.py`, `launcher_runtime.py` and `launcher_control.py`; [user guide](../docs/getting-started.md#open-without-a-terminal).
- **Windows helpers without console flashes:** `process_options.py`, used by captured configuration/network/scanner processes.
- **Light/Deep scope and timing:** `scanner/commands.py`, `security/scope.py` and `jobs/supervisor.py`.
- **Reports and unfinished-check retry:** `api/scans.py`, `storage/json_store.py` and `static/js/scan.js`.
- **Last recorded address and time:** `storage/device_inventory.py` and `static/js/device-library.js`.
- **Priorities and limits:** `risk/catalogue.py` and `risk/engine.py`.
- **AI validation and provenance:** `explanations/service.py`, `format.py` and `validation.py`.
- **CVE research:** `api/cves.py`, `scanner/cve.py` and `static/js/cves.mjs`.
- **Terminology help:** `static/js/word-help.mjs` and `word-definitions.mjs`.
- **Export privacy and keyboard behaviour:** `api/report_export.py` and `static/js/report-export.mjs`.

Use the [test guide](../tests/README.md) for corresponding checks. Runtime reports
belong in the configured data store, not in this source directory.
