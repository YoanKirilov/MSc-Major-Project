# Release and verification gates

Updated 29 October 2026. This is a procedure, not release approval. See
[current results](verification-status.md) and the [quality plan](quality-plan.md).
Earlier audits/OS failures remain in [release-check history](archive/snapshots/release-checks-20261029.md).

1. Record source identity, dependency locks, platform and authorisation boundaries.
2. Run [offline and selected browser checks](testing.md) in an isolated development environment.
3. Build/install a fresh wheel and verify its pages, assets, saved-result lifecycle and dependencies.
4. Run dependency, static and secret checks in a separate security environment.
5. Verify backup/restore using copies and new folders. Preserve originals.
6. Run separately authorised live/lab evaluation only on confirmed targets, and reader
   evaluation only with its real participants/protocol. Obtain independent review.

```powershell
.\.venv-quality\Scripts\python.exe -B scripts/check.py
.\.venv-quality\Scripts\python.exe -B scripts/check.py --browser-only --browser-engines chromium,firefox
.\.venv-quality\Scripts\python.exe -B scripts/check_package.py
```

Package verification creates its own environments. `--offline --wheelhouse <folder>`
is available only after preparing the required pinned wheels. It does not update
the normal runtime. The owner-deferred WebKit issue remains a verification limit;
selected-engine passes are not a complete matrix pass or permission to change OS protections.

```powershell
python -m venv .venv-quality-security
.\.venv-quality-security\Scripts\python.exe -m pip install -r requirements-security.lock
.\.venv-quality-security\Scripts\python.exe -B scripts/check_security.py
```

The security gate checks the complete applicable pinned graphs, static findings and
potential secrets. Unavailable/incomplete audits are not clean results; no automatic
advisory ignores or runtime upgrades are implied. Preserve raw results privately.
Local passes do not constitute ISO/security/accessibility certification or a new
hosted-CI result. Commit/push/deployment and independent release approval are separate actions.
