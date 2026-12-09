<p align="center">
  <img src="docs/assets/netguard-banner.svg" alt="NetGuard AI: local network assessment with clear explanations and practical next steps" width="100%">
</p>

# NetGuard AI

**Local network checks, explained for home users.**

NetGuard AI is an MSc research prototype that turns selected Nmap observations into
device reports, review priorities and practical first actions. Python and FastAPI run
the local application; Ollama can select reviewed explanation wording while the
recorded evidence and assessment rules stay in control.

[![Offline and browser checks](https://github.com/YoanKirilov/MSc-Major-Project/actions/workflows/checks.yml/badge.svg)](https://github.com/YoanKirilov/MSc-Major-Project/actions/workflows/checks.yml)

[Get started](docs/getting-started.md) · [Documentation](docs/README.md) ·
[How it works](docs/system-workflow.md) · [Tests](tests/README.md) ·
[Repository map](docs/repository-layout.md)

## What you can do

| Feature | What it provides |
| --- | --- |
| Desktop launcher | One-click everyday Windows startup, browser access and controlled shutdown |
| Light assessment | Selected or discovered authorised devices; 12 TCP and three UDP ports |
| Deep assessment | One selected device; all 65,535 TCP ports and 25 selected UDP ports |
| Evidence-based review items | Fixed rules, explicit priority, supporting observations and assessment limits |
| Local AI wording | Reviewed alternatives, validation, saved provenance and fixed-guidance fallback |
| Saved reports and My devices | Local history, address observation times, names and personal review tasks |
| Report management | Search, private exports, recoverable deletion and backup tools |
| Optional CVE research | User-requested software references, with uncertain matches kept separate |

An open service is an observation to interpret. No findings, a checklist mark or an
AI explanation establishes that a device is secure. Coverage and unfinished checks
remain part of every assessment.

## Open NetGuard

After initial setup, double-click **Start NetGuard.cmd** or use the **NetGuard AI**
desktop shortcut. On Windows, NetGuard starts in the background and opens the
browser without a separate startup window. Double-click the shortcut again to
return to the app. To finish, right-click its icon in the Windows notification
area beside the clock and choose **Close NetGuard**; confirm to stop the owned backend.

Closing the browser tab leaves NetGuard running. Starting the launcher opens the
application; a scan still requires its usual target selection and permission confirmation.

The [desktop launcher guide](docs/getting-started.md#open-without-a-terminal) covers
first-time requirements, controls and startup problems. Initial installation is
still required on each computer.

## First-time Windows setup

Install **Python 3.11+**, **Nmap** with the required platform permissions, and
**Ollama**. Windows also needs the appropriate Npcap installation. From this folder:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.lock -e .
ollama pull llama3.2:3b
.\.venv\Scripts\python.exe -m app doctor
.\scripts\create_desktop_shortcut.ps1
```

Then double-click **NetGuard AI** on the desktop or **Start NetGuard.cmd** in this
folder. The launcher opens the private browser session automatically. The app binds
to loopback and keeps the normal report store in the OS user-data directory.

The shortcut script is optional: the project-folder launcher works without it.
See [installation, troubleshooting, Linux commands and configuration](docs/getting-started.md)
for the complete setup and terminal alternative. In VS Code, **NetGuard: Start backend**
remains the supplied task.

## Follow a result through the application

1. **Choose an authorised scope.** Select Light or one device for Deep, then confirm permission.
2. **Collect observations.** Nmap responses are parsed and saved with coverage information.
3. **Apply fixed rules.** Supported observations receive a review priority and approved actions.
4. **Prepare explanations.** Local AI can select reviewed wording; fixed guidance remains available.
5. **Review or revisit.** Open the saved report, record personal checks or return through My devices.

The [system workflow](docs/system-workflow.md) explains each stage. The
[application guide](app/README.md) maps it to the source files.

## Find your way around

| Folder | Start here |
| --- | --- |
| [`app/`](app/README.md) | Backend, scanner, rules, local AI, storage and browser interface |
| [`docs/`](docs/README.md) | Setup, architecture, reference guides and recorded project status |
| [`tests/`](tests/README.md) | Python, JavaScript and browser regressions; explicit live-test opt-ins |
| [`scripts/`](scripts/README.md) | Repeatable checks, packaging, benchmarks and evaluation preparation |
| [`deployment/`](deployment/README.md) | Optional, deferred Pi-hole deployment material |
| [`.github/`](.github/README.md) | GitHub Actions and contribution guidance |

Evaluation templates live in [`docs/evaluation/templates/`](docs/evaluation/templates/README.md).
Dated plans and earlier verification records live in the
[documentation archive](docs/archive/README.md).

## Development and evidence

Run the [offline checks](docs/testing.md), [synthetic browser workflows](tests/README.md#browser-workflows)
and [package/security checks](docs/release-checks.md) in their documented environments.
The workflow badge links to GitHub's actual outcome; recorded local checks retain
their own source version, environment and limitations.

[Implementation notes](docs/implementation-status.md),
[verification records](docs/verification-status.md) and the
[evaluation guide](docs/evaluation.md) distinguish working features from completed
verification and reader research. Broader reader benefit and AI's contribution need
their own evaluation.

Local dissertation bundles in `testing/` and `others/`, private reports, environments
and generated artifacts are excluded from Git. They are separate from the runnable
`tests/` suite. See the [repository map](docs/repository-layout.md) for the full layout.

## Scope

Scan only networks and devices you own or have permission to assess. The prototype
restricts its configured private IPv4 scope, but cannot independently establish
permission. Password attacks, automatic remediation, botnet monitoring and complete
device-security certification are outside this product's scope.
