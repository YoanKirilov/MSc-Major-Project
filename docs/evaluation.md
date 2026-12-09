# Evaluation and remaining environment work

Updated 29 October 2026. [Current verification](verification-status.md) distinguishes
implementation from actual outcomes. The [controlled kit](controlled-evaluation.md)
now provides reading-view generation, a lab expectation checker and an empty
tool-comparison rubric. The lab checker never starts a scan. Generated model views,
empty templates and existing home scans are not a completed reader or lab study.

Automated checks establish software behaviour. They do not establish that nontechnical
people understand the report or that every device on a live network will answer.

For current revision-specific results and remaining limits, use the
[verification index](verification-status.md). Dated baseline records are retained;
they are not claims that newer unpublished changes have passed hosted evaluation.

## Future improvement: optional Pi-hole naming

Decision, 30 September 2026: Pi-hole deployment and live evaluation are deferred at the
project owner's request. Describe it in the dissertation's improvements/future-work
section, not as an evaluated feature of the current system. The prepared connector and
synthetic tests remain for possible later use; no Pi-hole service or credentials are needed
for the current Light/Deep evaluation.

A future deployment could supplement device names with a router/DNS/DHCP service's
recorded names. Evaluate freshness, reassigned addresses and matching against known
device identities; a name is neither proof of ownership nor a security assessment.
Any benefit to name coverage needs measurements against a configured instance. The
existing [setup notes](pihole-setup.md) are retained as future-work preparation only.

## Reproducible installation

Use Python 3.12 on the intended Ubuntu lab host. In a new virtual environment, install
`python -m pip install -r requirements-dev.lock -e ".[dev]"`, then run `python -m pip check`.
Windows/Python 3.14 installed-wheel checks and the recorded hosted Windows/Ubuntu,
Python 3.12/3.14 baseline are linked from the verification index. The baseline's
synthetic browser/package results do not verify the current uncommitted working
tree or the intended live Ubuntu lab. Record the exact revision, environment and
artifact folder when repeating installation or reference-platform evaluation.

Run the offline Python suite and the JavaScript tests described in `testing.md`.
Build a wheel with `python -m build --wheel`. Install the wheel and `requirements.lock`
in another environment and run it from outside the source checkout. Check `/`,
`/settings`, `/history`, a report page and each referenced static asset.

## Browser workflow

Set `RUN_BROWSER_TESTS=1` and run `pytest tests/browser_test_workflow.py`.
The default engine is downloaded Chromium. Install the desired engines with
`python -m playwright install chromium firefox webkit`, then use
`python scripts/check.py --browser-only --browser-engines chromium,firefox,webkit`.
`BROWSER_CHANNEL=msedge` is an optional Chromium-only override for installed Edge;
it does not select Firefox/WebKit. Record the actual engine and version.
This test uses a real browser with synthetic scanner/provider responses and isolated
JSON files. It covers waiting for explanation processing, a completed report,
refresh without resubmission, saved history and an explicit Light known-host rescan.
Model-outage cases retain factual results without the removed AI-outage banner or
wording-retry button. The test separately invokes the explanation-recovery API and
reopens its saved phase without another Nmap scan; that is API-only coverage, not
a user-facing retry control. Supporting information identifies wording provenance.

## Live lab protocol

Record authorisation, interface, exact private subnet and one known test-host IP before
testing. Verify that saved scope and active interface agree. This development session
found a saved `192.168.0.0/24` scope but detection reported `192.168.91.0/24`; neither
range should be assumed to be the next authorised target.

Use `APP_DATA_DIR` pointing to a new test folder. Confirm Nmap/Npcap or Linux scan
permissions, start Ollama and confirm the configured model. Run a Light known-host
scan first. Record target/profile, versions, elapsed time, terminal collection state,
per-host attempts/reasons, device/service counts and AI status. Compare service claims
with independently known host configuration. Then test cancellation, a deliberately
unreachable lab host and retry of unfinished checks. Run Deep only against the single
approved lab VM and compare its known services. Keep scan JSON private and sanitise
identifiers before including evidence in the dissertation.

A timeout is a result about coverage, not a passed security check. Report which checks
completed and which could not. If future Pi-hole evaluation is resumed, it needs a real v6 instance
and its API credentials; compare imported names with its DHCP/network table and test an
expired/reassigned address. A router import needs a documented vendor API or a sample
DHCP/client export; there is no single format supported by all routers. Routing tables
alone do not provide a reliable list of device names.

## Nontechnical-reader study

Use [the session kit](evaluation-session.md) and the header-only
[results template](evaluation/templates/evaluation-results-template.csv). Neither contains invented participant results.

Recruit participants who do not work in computing, using the university's required
consent/ethics process. Use synthetic examples: an observed service needing review,
zero findings, no responding devices, an incomplete scan and an AI outage. Do not use
participants' home-network identifiers. Use the [controlled preparation kit](controlled-evaluation.md) with identical facts
and layout. Counterbalance reviewed-fixed and actual model-selected wording when
testing added AI value; original rule wording can be a third baseline. The mixed
production report alone cannot isolate an Ollama contribution.

Ask each participant, in their own words:

1. What did the scan actually find?
2. What did it not check or establish?
3. Which step would you take first, and why?
4. Does the report prove the device is safe or has been hacked?
5. Which words or screen elements were confusing?

Record anonymous participant ID, report condition, correct answers (0/1 for the first
four questions), time to answer, clarity rating (1–5), confidence and free-text comments.
Have a second reviewer check a sample of the answer scoring. Compare comprehension,
time and misleading interpretations; a higher clarity rating alone is insufficient.
Use the findings to revise reviewed wording and rerun the relevant cases. The study
has not yet been conducted; no participant responses or effectiveness claims are fabricated.

The [18 October extension](evaluation-session.md#first-action-and-inclusive-evaluation---18-october-2026)
adds first-action, uncertain-CVE and assistive-technology tasks. Shorter paragraphs,
native controls and passing browser tests remain implementation evidence, not a
measured improvement in reader understanding or certified accessibility.
