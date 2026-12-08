# Controlled evaluation: executable preparation

This kit prepares evidence and study materials. It does not install lab services,
start scans, recruit participants or supply completed evaluation results.

## 1. Prepare separate reading conditions

With the development Python environment, run from the project root:

```powershell
.\.venv-quality\Scripts\python.exe -B scripts/prepare_evaluation.py --output .test-artifacts/reading-kit
```

This creates original and reviewed-fixed conditions for five fictional cases:
Telnet, HTTP, completed checks with no findings, no responders and incomplete checks.
There is no AI condition unless actual validated local Ollama output is obtained:

```powershell
.\.venv-quality\Scripts\python.exe -B scripts/prepare_evaluation.py --output .test-artifacts/reading-kit-ollama --ollama
```

Choose a new folder on each run. Linux users can substitute their development
environment's `bin/python`. Both commands use an isolated synthetic JSON store;
they never scan or modify normal reports. Keep the facilitator manifest private:
it maps opaque HTML filenames to conditions and records identical factual hashes,
model/prompt/output, changed fields, rejection and fallback metadata. The participant
pages share layout and factual counts, use the same facilitator questions, and
contain no condition labels.
No script, network resource or real home identifier is embedded in the pages.

`original` uses stored rule guidance. `reviewed_fixed` uses reviewed plain wording.
`ollama_selected` uses actual validated model selections, including originals left
unchanged by the model; it does not fill those fields with editorial alternatives.
Unchanged wording is a valid outcome, not invented AI improvement. Invalid, absent
or synthetic-provider output cannot create an eligible AI condition. Check the
manifest and independently review every page before participant use.

Use `reader-results.csv` (header only), counterbalance condition/scenario order and
follow [the consent, questions and scoring protocol](evaluation-session.md).
The fixed-versus-Ollama comparison addresses added AI value. Comparing the complete
application to raw Nmap instead evaluates the combined interface. Do not attribute
layout/editorial benefits entirely to the model. Participant evidence and independent
scoring remain required; generated materials do not establish comprehension.

## 2. Establish independent lab ground truth

Use only a deliberately configured isolated lab host. Record authorisation,
platform, service configuration, exact target and tool versions before scanning.
Independently check listening services (for example with the host's service manager
and socket listing), rather than using NetGuard's own result as ground truth.

| Scenario | Expected observation | Negative/control case |
| --- | --- | --- |
| Telnet | Probed Telnet response and R01 | Service stopped; recorded closed port |
| HTTP | Probed plain HTTP response and R03 | TLS-wrapped HTTP must not become a plain-HTTP finding |
| SMBv1, Deep | Valid negotiation evidence and R08 | Valid supported-dialect evidence without SMBv1 |
| SMB signing, Deep | Valid optional-signing evidence and R09 | Valid negotiation evidence requiring signing |
| Unknown device | Qualified or unresolved identity | Missing name must not imply intrusion |
| Unreachable host | Explicit unfinished coverage | No claim that unperformed checks passed |

Copy [the lab expectations template](evaluation/templates/lab-expectations-template.json) into a private artifact folder and replace
its example address, profile and expectations with the actual independently
verified configuration. Do not scan its example IP automatically. Check protocol
settings manually for SMB controls; an open port or missing finding is insufficient.
Do not enable insecure services on ordinary home/work devices just for evaluation.

After the authorised scan finishes, compare its saved `scan.json` read-only:

```powershell
.\.venv-quality\Scripts\python.exe -B scripts/check_lab_report.py --report .test-artifacts/lab/data/scans/REPORT-ID/scan.json --expectations .test-artifacts/lab/expected.json --output .test-artifacts/lab/comparison.json
```

The checker compares explicit port states, supported probed identities and rule IDs.
Unfinished targets, ambiguous identities and missing per-port evidence are not passes.
Deep may fold closed-port results; the checker then reports NOT_ASSESSED rather than
guessing. Use raw evidence/manual configuration review for such cases. It refuses
synthetic reports as live evidence and records input hashes. A match means only
that the specified observations matched; it is not a complete security assessment.
The checker does not verify whether the ground-truth configuration was truthful;
retain its independent supporting evidence for review.

## 3. Compare tools fairly

Use [the tool comparison template](evaluation/templates/tool-comparison-template.csv), initially empty. Select accessible comparators
with the supervisor; no competitor is installed or evaluated by this kit. Record
versions, equivalent hosts/ports/profiles, authentication and timing conditions.
Keep actual findings and unperformed checks separate. NetGuard uses Nmap, so the
comparison cannot claim an independent scanning engine or improved detection merely
because explanations/rules produce more report items. For usability, hold underlying
facts constant and score explanation, uncertainty, next action and evidence access.
Report detection outcomes and reader outcomes separately.

## 4. Retention and limitations

Reports remain local JSON until deliberately removed. Per-file bounds, bounded
guidance snapshots, retention previews, backups and deletion/Undo are implemented;
automatic expiry of every report and secure erasure are not. Preview retention
before applying any separate maintenance decision. See [storage lifecycle](storage-lifecycle.md).
Local model input excludes raw addresses/names/scanner XML; public CVE research
still sends a software fingerprint to NVD on explicit request. Local execution
does not establish anonymity, encryption at rest or complete privacy compliance.
