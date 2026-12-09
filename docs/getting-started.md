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
.\scripts\create_desktop_shortcut.ps1
```

Double-click **NetGuard AI** on the desktop. Creating the shortcut is optional;
**Start NetGuard.cmd** in the project folder opens the same launcher. If local
PowerShell policy prevents the shortcut script from running, use that project-folder
launcher. No execution-policy change is required for daily startup.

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

After initial setup, double-click **NetGuard AI** on the Windows desktop or
**Start NetGuard.cmd** in the project folder. The launcher starts the local backend,
then opens its authenticated session in the default browser. On Windows, normal
startup stays in the background; no separate launcher window needs to stay visible.
A NetGuard icon in the notification area beside the clock provides optional
controls. If Windows puts it in the overflow area, use the **Show hidden icons**
arrow beside the clock.

| Control or action | Behaviour |
| --- | --- |
| Double-click the desktop shortcut again | Reopen the running app in the browser without showing a startup window |
| Notification icon: **Open NetGuard** | Open the app again; double-clicking the notification icon also opens it |
| Notification icon: **Setup help** | Open the local startup guide; installed packages without that guide use the project README |
| Notification icon: **Close NetGuard** | Ask for confirmation when the launcher owns a running backend, then stop it; completed results remain saved |
| Close only the browser tab | Leave NetGuard running; return using the desktop shortcut |
| Error window: **Try again** | Retry after correcting a startup problem; this window appears when recovery controls are needed |

Finish active checks before closing NetGuard. Confirmed shutdown stops work still
running; it does not turn unfinished checks into completed results. If the launcher
finds a backend started from a terminal or VS Code, it leaves that backend running
and offers **Close launcher** in the notification menu. Use the existing browser session, finish its work and
close the old backend once before switching to desktop startup.

Starting the launcher does not begin a scan. Select targets and confirm permission
in the app as usual. The same configured report store, shared display settings and
normal scope checks apply. Reopening the app does not create a new report.

### Shortcut and package details

`scripts/create_desktop_shortcut.ps1` creates the current user's shortcut after
setup. It targets `.venv/Scripts/pythonw.exe`, uses `-m app.launcher` as arguments
and sets the project folder as the working directory. It requires no administrator
permission, startup service or change to Windows security settings. After moving
the project, remove its old shortcut and run the helper from the new location.

Python with Tcl/Tk and the normal application dependencies must already be installed.
Installed packages also provide the `netguard` GUI entry point. For a diagnostic
terminal launch with visible controls, use
`.\.venv\Scripts\python.exe -m app launch --window`. Add `--no-browser` to wait
for **Open NetGuard** instead of opening the browser automatically. Windows uses
background startup by default; other platforms retain the visible launcher. If
Windows cannot create its notification icon, visible controls remain available.

The launcher listens on loopback. If its preferred port is occupied by another app,
it can reserve an available loopback port and open the matching session. Use the
launcher rather than assuming a fixed browser address. Duplicate-launch control
messages contain no session credential; the launcher keeps its private session URL
in memory. Local diagnostics rotate in `launcher.log` in the configured data folder
(one 1 MiB log and one retained backup).

### Startup troubleshooting

| What happens | Next step |
| --- | --- |
| The setup guide opens instead of the launcher | Complete the project's `.venv` setup; check that the project folder has not moved |
| The shortcut cannot find Python after moving the project | Remove the old project shortcut and recreate it using the helper in the new folder |
| Setup is incomplete | Install the pinned application dependencies and Python's Tcl/Tk component |
| The browser does not open | Recovery controls appear; check the default browser, then choose **Open NetGuard** again |
| The notification icon is not beside the clock | Check **Show hidden icons**, or reopen the app with the desktop shortcut |
| The data folder is busy or unavailable | Finish work in another instance using that store, close it normally and check that the folder is writable |
| Nmap or AI is unavailable | Check Settings for component status; saved reports remain readable and fixed guidance remains available when AI preparation fails |

For a source checkout, **Setup help** opens `docs/launcher-help.html`, which can also
be opened directly in a browser. The launcher removes the daily terminal step;
initial Python, application, Nmap/Npcap and Ollama/model setup is still separate.
It does not install software, download models or change scan permissions.

## Open from a terminal

For terminal startup on Windows, run:

```powershell
.\.venv\Scripts\python.exe -m app serve --port 8765
```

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

After Python changes, finish active work, use the notification menu's **Close NetGuard**
(or close the diagnostic window/backend task), then
start it again and reopen its session. Refreshing a browser tab alone does not reload
the Python application.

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
