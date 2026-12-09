# Tests

[Project home](../README.md) · [Full testing guide](../docs/testing.md) ·
[Recorded verification](../docs/verification-status.md)

This folder contains runnable tests. The separately ignored `testing/` folder in
the author's workspace contains generated dissertation evidence, not this test suite.

## Suite map

| Files | Purpose |
| --- | --- |
| [`unit/`](unit/) | Scope, commands, parsing, rules, storage, AI validation and resource handling |
| `integration_test_*.py` | API and workflow integration with prepared dependencies |
| `*.test.mjs` | JavaScript behaviour and component checks |
| `browser_test_*.py` | Opt-in Playwright workflows using synthetic scanner/provider responses |
| [`fixtures/`](fixtures/) | Prepared XML, synthetic data and browser/provider helpers |
| [`live_provider_test_ollama.py`](live_provider_test_ollama.py) | Explicitly opted-in local model requests |

## Offline checks

From the project root, with the development environment installed:

```powershell
.\.venv-quality\Scripts\python.exe -B scripts/check.py
```

The combined gate checks Python, JavaScript, syntax, lint and formatting. By default
it excludes browser workflows, live lab checks, human studies and actual model requests.

## Browser workflows

```powershell
.\.venv-quality\Scripts\python.exe -m playwright install chromium firefox webkit
.\.venv-quality\Scripts\python.exe -B scripts/check.py --browser-only --browser-engines chromium,firefox,webkit
```

These are real browser executions with synthetic scan/provider replies. They do not
scan a household network. GitHub Actions keeps each OS, Python and browser combination
visible in its [workflow](../.github/workflows/checks.yml).

## Focused checks

```powershell
.\.venv-quality\Scripts\python.exe -m pytest tests/unit/test_commands.py tests/unit/test_rules.py
node tests/report_export_ui.test.mjs
```

On Linux, use the virtual environment's `bin/python` path. See the
[testing guide](../docs/testing.md) for installation and selection options.

## Desktop launcher checks

[`unit/test_launcher.py`](unit/test_launcher.py) covers duplicate-open messages,
credential-free coordination, startup/port configuration, backend ownership and
launcher control behaviour. [`unit/test_background_launcher.py`](unit/test_background_launcher.py)
covers hidden reopening, recovery windows, queued notification actions and diagnostic
mode. These are part of the offline Python suite. The installed
package check also verifies the GUI entry point and launcher modules.

```powershell
.\.venv-quality\Scripts\python.exe -m pytest tests/unit/test_launcher.py
```

Native Windows startup, authenticated reopening and shutdown were also exercised
locally on 9 December; see the [verification record](../docs/verification-status.md#desktop-launcher-9-december-2026).
Unit/package checks do not substitute for native GUI verification or a home-user study.

## Live and research checks

Local model, lab and participant work require their documented explicit opt-ins.
Use [controlled evaluation](../docs/controlled-evaluation.md) and the
[reader-session protocol](../docs/evaluation-session.md) for the appropriate evidence.

Retain the source version, environment and original failures. Synthetic fixtures,
passing software tests and participant comprehension measurements are different results.
