# Workspace and handoff guide

Updated 29 October 2026. Documentation reorganised on 8 December 2026.

[Repository map](repository-layout.md) · [Setup](getting-started.md) · [Testing](testing.md)

## Source and generated material

- `app/` contains the application. `tests/` and `scripts/` contain the checks and tools.
- `docs/` contains current guides and [evaluation templates](evaluation/templates/README.md). The [archive](archive/README.md) keeps earlier records and guide versions.
- `.venv` runs the app. Use `.venv-quality` for development and browser tests and `.venv-quality-security` for audits.
- `testing/`, `others/` and `GENERATED-CONTENT.html` are local dissertation materials. Private results, logs and backups also live in `.test-artifacts/`. The report store is separate by default.

## Everyday desktop startup

Double-click **NetGuard AI** or **Start NetGuard.cmd**. On Windows the browser opens and the backend runs in the background. Double-click again to reopen it.

After a Python change, finish any active checks and choose **Close NetGuard** from the icon beside the clock. Reopen the app to load the change. Refreshing the browser alone will not restart Python.

## VS Code task

**NetGuard: Start backend** is the development alternative. Only one backend can use a report folder. If the task is already running, **Close launcher** leaves it running. Keep the private session link out of screenshots and logs.

Live Server only redirects to the backend. Run tests from the development terminal. After agent-run checks, confirm the test process is idle and stop only the instance created for that run.

On 29 October 2026, Windows blocked the compiled zeroconf module in the test environment. The [verification record](archive/records/cve-content-improvements-20261029.md) describes the pure-Python build of the same pinned version. Windows security controls and the mDNS tests stayed enabled.

## Cleanup

Run `.\scripts\clean_workspace.ps1` for a preview. Check each path before using `-Apply`. Keep evidence, lock files and virtual environments outside routine cleanup.

On 29 October 2026, 83 records and 11 earlier guides moved to the [archive](archive/README.md). The backup and move manifest are in `.test-artifacts/docs-organisation-20261029/`.

The [repository map](repository-layout.md#path-changes-on-8-december-2026) lists the paths changed on 8 December 2026. See [workspace history](archive/snapshots/workspace-20261029.md) for earlier changes.
