# Testing guide

Use [verification status](verification-status.md) for actual outcomes. This page
explains how to run checks; it does not imply the commands have passed on every revision.
Run from the project root with isolated artifacts and preserve normal saved reports.

## Development environment

```powershell
python -m venv .venv-quality
.\.venv-quality\Scripts\python.exe -m pip install -r requirements-dev.lock -e ".[dev]"
.\.venv-quality\Scripts\python.exe -m pip check
.\.venv-quality\Scripts\python.exe -B scripts/check.py
```

Node.js is required for JavaScript checks. Linux users should use their environment's
`bin/python`. The combined offline gate covers Python, JavaScript, syntax, lint and
formatting. It excludes actual network scans, human studies and live model calls.
There is no separate VS Code offline task; only **NetGuard: Start backend** remains.

## Synthetic browser workflows

Install the selected Playwright engines, then run:

```powershell
.\.venv-quality\Scripts\python.exe -m playwright install chromium firefox
.\.venv-quality\Scripts\python.exe -B scripts/check.py --browser-only --browser-engines chromium,firefox
```

These are real browsers using synthetic scan/provider fixtures. Tests cover setup,
parallel jobs, recovery/refresh, reports, history/delete/Undo, labels, CVEs and layouts.
Do not call them live network scans. Narrow viewports are not physical-device or
screen-reader certification. WebKit is an available explicit engine, but its current
navigation investigation remains deferred; this guide does not remove it from CI.

## Model, lab and reader evaluation

`python scripts/check.py --ollama` explicitly opts into synthetic facts with the local
model. [Controlled evaluation](controlled-evaluation.md) generates separate original,
reviewed-fixed and actual validated model views. Offline generation cannot fabricate
an AI condition. Use [reader sessions](evaluation-session.md) for consent and scoring.

Actual lab scanning requires current authorisation, verified scope, an isolated store
and independently known configuration. The lab comparison script only reads saved
results; it never starts scans. Missing/unperformed checks are not passes. See
[evaluation protocol](evaluation.md). Do not copy a dated private IP as a universal target.

## Package, security and evidence

Follow [release checks](release-checks.md) for wheel, dependency/static/secret and
backup verification. Artifacts belong in ignored `.test-artifacts/`; private tokens,
raw network identifiers and real reports are not uploaded automatically. Preserve
failed runs, exact commands, source identity, platform and scoped reruns.

The full previous testing log is preserved in
[testing history](archive/snapshots/testing-20261029.md). Historical test totals and
installation/restart advice apply to their recorded environment, not current state.
