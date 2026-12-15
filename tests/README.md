# Tests and evaluation

[Project home](../README.md) · [Scripts](../scripts/README.md)

## Run the checks

Use Python 3.11+ and Node.js. From the project root on Windows:

```powershell
python -m venv .venv-quality
.\.venv-quality\Scripts\python.exe -m pip install -r requirements-dev.lock -e .
.\.venv-quality\Scripts\python.exe -B scripts/check.py
```

On Linux, use `.venv-quality/bin/python`. The default check runs offline Python tests, Node tests, lint, formatting and JavaScript syntax checks. Browser runs use prepared scan and model responses. Model calls are a separate opt-in. The evaluation-template test in this checkout still expects `docs/evaluation/templates/lab-expectations-template.json`, which was removed with the old documentation. Expect that test to fail unless the template is available. [Check runner](../scripts/check.py) · [Development dependencies](../requirements-dev.lock) · [Template test](unit/test_evaluation_kit.py)

## Browser workflows

```powershell
.\.venv-quality\Scripts\python.exe -m playwright install chromium firefox webkit
.\.venv-quality\Scripts\python.exe -B scripts/check.py --browser-only --browser-engines chromium,firefox,webkit
```

The Python unit suite covers scope, rules, storage and validation. Browser tests cover tasks such as opening a report, changing settings and sharing results. The launcher tests exercise reopening, backend ownership and recovery controls. [Python tests](unit/) · [Fixtures](fixtures/) · [Launcher tests](unit/test_launcher.py) · [Background startup tests](unit/test_background_launcher.py)

## Results in the final report

| Check | Recorded result | Report reference |
| --- | --- | --- |
| Original automated run | 1,066 Python passes and five skips. 324 JavaScript passes. The three browser engines recorded 550 passes and five failures across 185 cases each. An installed-package workflow passed. | Section 8.1, Table 9 |
| Browser follow-ups | The corrected inline help target-size check passed in all three engines. The Firefox reload timeout remained open. The Firefox CVE interaction passed on one repeat and the original cause remained unconfirmed. | Section 8.2.3, Table 11 |
| Lighthouse | Scan setup, a completed synthetic report and Settings each scored 100/100 on automated accessibility checks. Practical accessibility across the app needs further evaluation. | Section 8.4, Appendix E |
| Local models | All 54 requests using six prepared cases passed wording validation. Median response time was 16.80 seconds for Llama 3.2, 11.44 for Qwen 2.5 and 12.60 for Gemma 2 in this experiment. | Sections 8.5–8.5.1, Table 12 |
| Existing tools | Nmap and Nikto were each run three times against a temporary HTTP service. Nessus, Zenmap and Fing were compared using documentation. The results describe differences in reporting and scan coverage. | Section 8.6, Appendix F |
| Reader feedback | Two readers reviewed one saved report. Their comments led to suggestions for clearer directions to device settings and a clearer label for inconclusive checks. A direct comparison of reader understanding with fixed and AI wording remains outstanding. | Sections 8.3, 9.2.4 and 9.2.7 |

These are historical outcomes from the final report submitted on 14 December 2026. Sections 8–9 and Appendices E–F record the setups, original results and limitations. The presentation summarises the HTTP comparison and reader feedback on slides 4–5.
