# How NetGuard works

Desktop startup updated 9 December 2026; the dated network-monitor discussion below
retains its original scope. Implementation is separate from final verification;
see [current status](verification-status.md).

```mermaid
flowchart TD
    A[Select Light or one-device Deep] --> B[Confirm authority and current network]
    B --> C[Create unique job and save target/policy]
    C -->|Light discovery| D[Discover devices]
    D --> E[Run bounded Nmap service checks]
    C -->|Known hosts or Deep| E
    E --> F[Parse evidence and record coverage/failures]
    F --> G[Apply deterministic rules and optional enrichment]
    G --> H[Save factual JSON]
    H --> I[Send selected structured facts to local Ollama]
    I --> J[Validate wording and save provenance/fallback]
    J --> K[Open report with evidence and next steps]
```

## 1. Start and authorise

After initial setup, the Windows desktop launcher starts the local app and opens
its authenticated browser session without a separate visible startup window.
Return by double-clicking the desktop icon again. Finish checks before choosing
**Close NetGuard** from its notification icon beside the clock. Closing the browser
alone leaves the backend running. Startup does not begin a scan. See the
[desktop guide](getting-started.md#open-without-a-terminal).

FastAPI serves the browser UI on loopback. A private bootstrap link establishes a
local session; mutations also require origin/CSRF checks. The user confirms authority.
The backend validates the private IPv4 scope and current adapter before creating a job.
A durable operation receipt prevents an uncertain reply or refresh from duplicating
an accepted scan. A private range or a previous confirmation is not network ownership.

## 2. Collect bounded observations

Light checks 12 selected TCP ports and three UDP ports. Discovery mode first observes
the authorised range; Light known-host mode uses the supplied list. Deep checks one
selected device, all TCP ports and 25 selected UDP ports. Selected Nmap scripts gather
service/configuration evidence; no password attack or exploitation is performed.

One backend admits up to five jobs. Host probes share a two-slot budget; analysis
has its own one-slot capacity. Every job has its own ID, immutable target and folder.
Queue waiting and active execution have separate limits. Failures, retries and
terminal attempt records are saved without calling unperformed checks successful.

The 29 October source separates fresh Windows OS connection monitoring from full
Nmap adapter binding at probe/stage boundaries. A monitor-only success cannot
authorise a waiting full-binding check. Changed, unavailable or delayed observations
still stop probing. New live reliability validation remains pending.

## 3. Interpret evidence

The parser distinguishes a probed service from a port-name guess. Deterministic rules
produce selected review findings with evidence, priority, limitations and suggested
checks. Optional name/advertisement/certificate observations add context. Names and
possible types are qualified hints; an advertisement is not a successful service check.
Neither an open port nor an absent response proves compromise or safety.

## 4. Save facts and prepare wording

Original scan facts remain in local JSON before wording preparation. Ollama receives
selected structured facts/reviewed choices without IP/MAC addresses, hostnames or raw
scanner XML. It selects source-bound alternatives rather than inventing findings.
Accepted output is validated and saved with provider/model/prompt and fallback
metadata. Rejected or unchanged fields can use reviewed display guidance. A model
outage must not make factual evidence inaccessible or create a safety conclusion.

The dashboard continues polling through analysis and opens the saved report when
preparation finishes. Refresh reconnects to the same accepted job. It does not
start another scan. Some checks may remain incomplete even if AI preparation succeeds.

## 5. Read and manage reports

Reports distinguish discovered addresses, completed device checks and unfinished
work. They provide device details, contextual review guidance, personal checklists
and technical evidence. User nicknames and checklist selections are annotations,
not new scanner observations or verified repairs. Retry creates a linked report
limited to eligible unfinished targets, after current-scope validation.

Saved reports and My devices provide history, qualified matching and comparisons.
Deletion is recoverable; export has a privacy preview. No automatic retention purge
or secure-erasure claim is made. See [storage lifecycle](storage-lifecycle.md).

## 6. Optional research and evaluation

CVE research is an explicit separate action. Only a supported software fingerprint
is sent to NVD; version references and related-product leads remain separate from
confirmed findings. Ollama does not invent CVE links. See [CVE policy](cve-references.md).

The evaluation kit uses fictional facts and separate original/reviewed-fixed/actual
model conditions. It does not demonstrate reader comprehension or live detection
accuracy by itself. See [controlled evaluation](controlled-evaluation.md).
