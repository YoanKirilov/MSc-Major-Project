# NetGuard AI (Network Assessor)

NetGuard is a local home-network assessment prototype for people without computing
knowledge. It combines Nmap observations, selected assessment rules, qualified
device information and reviewed plain-language explanations selected by local Ollama.

**Documentation:** start with [the documentation guide](docs/README.md) and
[the complete system workflow](docs/system-workflow.md).
**Current delivery state:** [implementation status](docs/implementation-status.md).
**What has actually passed:** [verification status](docs/verification-status.md).
The 29 October changes are implemented in source but final verification is pending.
Do not treat an older successful scan as validation of the current changes.

## What the application does

- Light scans an authorised local range or selected hosts using 12 TCP and three UDP
  ports. Deep checks one explicitly selected device using all TCP ports and 25 UDP ports.
- Nmap identifies responding services; deterministic rules interpret selected
  observations, including insecure services and Deep SMB negotiation settings.
- Device names and types are qualified clues with sources, not verified identities.
- Factual results are saved before local Ollama prepares reviewed wording. Evidence,
  priorities, limitations and fallback provenance remain available.
- Up to five jobs can be admitted to one backend; host probes and model work have
  separate bounded capacities. Refresh recovers an existing job without resubmission.
- Saved reports, device inventory, nicknames, personal review checklists, comparisons,
  private exports and recoverable deletion use local JSON and revision-safe updates.
- Optional user-requested CVE research returns version references and related-product
  leads. Neither confirms a vulnerability on the device.

The project does not test passwords, detect botnet behaviour, inspect firmware fully,
automatically isolate devices or establish Internet exposure. No complete security,
accessibility-certification or reader-comprehension claim is made.

## Requirements and installation

Use Python 3.11 or later, Nmap with the required scan permissions (Npcap on Windows),
and Ollama with the configured local model. Node.js and development dependencies
are needed for the combined verification scripts, not ordinary application use.

From the project root on Windows:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.lock -e .
ollama pull llama3.2:3b
.\.venv\Scripts\python.exe -m app doctor
.\.venv\Scripts\python.exe -m app serve --port 8765
```

On Linux, use the environment's `bin/python` path. The server binds to loopback.
Open the private session URL printed after startup; keep its token out of shared
screenshots, commits and reports. Ollama is installed separately. The app can start
an installed local server and warm the installed model; it does not download models.

## VS Code and Live Server

Choose **Terminal > Run Task > NetGuard: Start backend**. This is the only project
task. It can also run when the folder opens if VS Code permits automatic tasks.
The browser opens after the backend is ready. Stop the existing backend before
starting another instance of the same data folder; do not delete its lock file.

Right-click `app/templates/dashboard.html` and choose **Open with Live Server**
for the preview shortcut. It redirects to the backend on port 8765; the Python
backend must already be running. Custom ports require their printed session URL.
Restart the backend task after Python changes, then reload its browser session.
No hidden verification backend should be left occupying the normal task's port.

## Using the application

1. Review the detected connection and authorised scope. Scan only your own or
   explicitly authorised network/devices; a familiar private range is not authority.
2. Choose Light, or select one device for Deep, confirm permission and press Scan.
3. Wait through collection, optional enrichment and report wording preparation.
4. Read the coverage and unfinished checks before interpreting the review items.
5. Use Saved reports or My devices to return to recorded observations. Run again
   returns to setup; retry targets only eligible unfinished hosts in a new report.

No findings does not prove safety. A failed check is not a passed check. User labels
and checklist selections do not change scanner evidence or prove a repair.

## Configuration and saved data

The default data directory is the OS user-data directory for `network-assessor`.
Settings stores network/interface, mDNS and raw-output preferences. The application
does not automatically read `.env` files. Environment changes take effect at startup.

| Variable | Purpose / default |
| --- | --- |
| `APP_DATA_DIR` | Explicit local data directory; one backend owns it |
| `APP_NMAP_PATH` | Nmap executable; otherwise detected |
| `APP_ALLOWED_NETWORK` | Server scope override; otherwise bounded automatic detection |
| `APP_MAX_CONCURRENT_SCANS` | Admission limit, default 5; separate probe limits remain |
| `APP_AI_PROVIDER` | `ollama` |
| `APP_AI_BASE_URL` | Loopback HTTP origin, default `http://127.0.0.1:11434` |
| `APP_AI_MODEL` | Default `llama3.2:3b` |
| `APP_AI_TIMEOUT_SECONDS` | Per-provider request timeout, default 60 seconds |
| `APP_AI_AUTOSTART` | Maintain installed local Ollama, default enabled |

See [architecture](docs/architecture-current.md), [storage lifecycle](docs/storage-lifecycle.md)
and [backup/recovery](docs/storage-backups.md). The [API reference](docs/api-reference.md)
describes authenticated endpoints. Reports do not expire automatically.
Pi-hole remains [deferred future work](docs/pihole-setup.md); it has no task or current
Settings control and is not needed to run NetGuard.

## Development, testing and evaluation

Use [testing instructions](docs/testing.md) for offline, browser and provider checks,
and [release checks](docs/release-checks.md) for package/security gates. Development
and security tools belong in separate environments from the normal running app.
The WebKit navigation investigation remains deferred; the CI matrix is not disabled.

[Controlled evaluation](docs/controlled-evaluation.md) prepares blinded synthetic
reading views and checks saved lab observations against independent expectations.
[Reader sessions](docs/evaluation-session.md) require real participants and consent.
Generated materials and passing automation are not completed user research.

Historical development logs and earlier README versions are in the
[documentation archive](docs/archive/README.md). Current guides take precedence
over historical setup instructions, runtime statements and test totals.
