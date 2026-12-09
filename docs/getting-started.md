# Getting started

[Project home](../README.md) · [Documentation](README.md)

NetGuard runs as a local FastAPI application. Python serves the interface, Nmap
collects observations, and an installed local Ollama model can prepare reviewed wording.

## Requirements

- Python 3.11 or later.
- Nmap, with the scan permissions and platform support required for TCP and UDP.
  Windows needs an appropriate Npcap installation.
- Ollama and the selected model for local AI wording.
- Node.js and development dependencies only when running the combined test tools.

Ollama is installed separately. NetGuard can start an installed local server and
warm an installed model; it does not download models itself. Fixed guidance remains
available when AI preparation is unavailable or rejected.

## Install on Windows

Run these commands from the project root:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.lock -e .
ollama pull llama3.2:3b
.\.venv\Scripts\python.exe -m app doctor
.\.venv\Scripts\python.exe -m app serve --port 8765
```

## Install on Linux

Use the equivalent environment paths after installing the platform requirements:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.lock -e .
ollama pull llama3.2:3b
.venv/bin/python -m app doctor
.venv/bin/python -m app serve --port 8765
```

Installing Python dependencies alone does not provide Nmap, packet-capture support
or the scan permissions required by the chosen profile.

## Open without a terminal

After initial setup, Windows users can double-click **Start NetGuard.cmd** in the
project folder or use a desktop shortcut targeting `.venv/Scripts/pythonw.exe`
with arguments `-m app.launcher` and the project folder as its working directory.
The installed package also provides a `netguard` GUI entry point. Python with
Tcl/Tk and the normal application dependencies must already be installed.

Run `scripts/create_desktop_shortcut.ps1` once after setup to create the shortcut
for the current Windows user. It does not change startup services or require admin
permissions.

The launcher opens the authenticated browser session after startup, shows errors
without a terminal, and owns the backend until **Close NetGuard** is confirmed.
Repeated opens return to the same launcher through local control messages that
contain no session credential. If a terminal-started backend already owns the
store, it is preserved; finish its work and close it once before switching.

Starting the launcher never starts a scan, installs software or downloads a model.
See the [plain-language launcher guide](launcher-help.html).

## Open from a terminal

Use the private session URL printed after startup. Keep its token out of shared
screenshots, reports and commits. The backend binds to loopback. Custom ports use
their own printed session URL.

One backend owns a data directory. Stop that backend before starting another
instance against the same store; deleting a lock file is not a handover mechanism.

## VS Code and Live Server

Choose **Terminal → Run Task → NetGuard: Start backend**. This is the supplied
project task. VS Code may offer to run it when the folder opens.

The Live Server shortcut on `app/templates/dashboard.html` redirects to the backend
on port 8765. It does not run Python or start a scan by itself. The backend must
already be running; custom ports require the printed session URL.

After Python changes, finish active work, restart the backend task and reload its session.

## First assessment

1. Review the current connection and configured private IPv4 scope.
2. Choose Light, or select one authorised device for Deep.
3. Confirm permission and start the scan.
4. Read completed coverage and unfinished checks before interpreting review items.
5. Revisit observations through Saved reports or My devices. Retrying unfinished
   checks creates a separate report for the eligible targets.

The [system workflow](system-workflow.md) explains the result stages in more detail.

## Configuration and saved data

The default store is the OS user-data directory for `network-assessor`. The app does
not automatically load `.env` files; configure environment variables before startup.

| Variable | Purpose or default |
| --- | --- |
| `APP_DATA_DIR` | Explicit local data directory; one backend owns it |
| `APP_NMAP_PATH` | Nmap executable; otherwise detected |
| `APP_ALLOWED_NETWORK` | Server scope override; otherwise bounded automatic detection |
| `APP_MAX_CONCURRENT_SCANS` | Admission limit, default 5; separate execution limits remain |
| `APP_AI_PROVIDER` | `ollama` |
| `APP_AI_BASE_URL` | Loopback HTTP endpoint, default `http://127.0.0.1:11434` |
| `APP_AI_MODEL` | `llama3.2:3b` |
| `APP_AI_TIMEOUT_SECONDS` | Individual provider request timeout, default 60 seconds |
| `APP_AI_AUTOSTART` | Maintain the installed local Ollama server, enabled by default |

Settings also records the selected network/interface, mDNS and raw-output preferences.
See [architecture](architecture-current.md), [storage lifecycle](storage-lifecycle.md)
and [backup/recovery](storage-backups.md) for the ownership and persistence details.

Pi-hole is [deferred optional work](pihole-setup.md), not a requirement for starting NetGuard.
