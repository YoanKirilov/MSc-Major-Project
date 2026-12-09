# Workspace and handoff guide

Updated 29 October 2026. [Documentation index](README.md) and [architecture](architecture-current.md)
describe the current project. Earlier cleanup records are preserved in
[workspace history](archive/snapshots/workspace-20261029.md).

## Source and generated material

- `app/`: application source, templates, static modules and bundled demo content.
- `tests/`: synthetic regressions plus explicitly opt-in provider/lab/human checks.
- `scripts/`: repeatable checks, packaging, security and evaluation preparation.
- `docs/`: current guides/templates; `docs/archive/records/` contains dated records,
  and `docs/archive/snapshots/` preserves superseded long-form guide versions.
- `docs/evaluation/templates/`: the empty evaluation forms and example lab expectations.
- Local `testing/`, `others/` and `GENERATED-CONTENT.html`: generated dissertation
  material, excluded by the shared `.gitignore`; separate from runnable `tests/`.
- `.venv`: normal runtime; `.venv-quality`: development/browser checks;
  `.venv-quality-security`: isolated audit tools. Other existing environments may
  be retained evidence; they are not automatically deleted.
- `.test-artifacts/`: ignored private reports, generated materials, logs and backups.
  The normal data folder is separate unless explicitly configured otherwise.

Documentation organisation on 29 October moved 83 historical records into
`archive/records/` and preserved 11 previous guide versions in `archive/snapshots/`.
The local pre-change ZIP and relocation manifest are in ignored
`.test-artifacts/docs-organisation-20261029/`. All 109 original documentation/README
files were verified against that backup; no saved application results were moved.

## Everyday desktop startup

After initial setup, use **NetGuard AI** on the Windows desktop or **Start NetGuard.cmd**
in the project root. Normal Windows startup runs in the background with no visible
launcher window. Finish checks and choose **Close NetGuard** from its notification
icon beside the clock before restarting after Python changes. Browser refresh alone does not restart the backend. See the
[launcher instructions](getting-started.md#open-without-a-terminal).

This is the normal daily route for home users. The VS Code task below remains an
alternative for development; do not start both against the same store. A launcher
finding a separately started backend preserves it and provides **Close launcher**.

## VS Code task

On 29 October, Windows application control blocked an optional compiled zeroconf
module in `.venv-quality`; the normal app environment loaded its pinned copy.
The QA environment now uses the supported pure-Python build of the same
zeroconf 0.151.3. Version locks and Windows security settings were not changed.
If recreating QA on this machine reproduces that restriction, use upstream's
`SKIP_CYTHON=1` source-build option for that pinned dependency in QA, rather than
disabling Windows controls or skipping the mDNS regressions. See the
[verification record](archive/records/cve-content-improvements-20261029.md).

**NetGuard: Start backend** is the only configured project task. Pi-hole and offline
tasks and their prompts were removed. Run checks from the development terminal.
Live Server redirects to the Python app; it cannot execute scans itself.

After agent-run verification, stop only its own backend after confirming idle state
and process identity. Do not leave a hidden process occupying port 8765 and then
ask the user to start the VS Code task. Never stop another listener or active job.
The task terminal contains the private session link; do not publish it.

## Cleanup

The [repository map](repository-layout.md) records the 8 December documentation
organisation. Application, script and dependency entry points retain their existing
locations. Generated evidence and environments are retained locally.

The existing helper provides a narrow preview:

```powershell
.\scripts\clean_workspace.ps1
```

Inspect the exact resolved targets before using its separate `-Apply` option.
Do not delete evidence, locks, virtual environments or generated study results
merely because they are not imported by the app. Documentation organisation does
not change the app store or remove historical results.
