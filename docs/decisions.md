# Current design decisions

Updated 29 October 2026. Historical reasoning is preserved in
[the decision log](archive/snapshots/decisions-20261029.md).

| Decision | Reason / boundary |
| --- | --- |
| Keep FastAPI | Existing async/API/job architecture supports the prototype; no justified framework migration |
| Keep local JSON | Preserve the agreed local design; one owner, atomic/revision-safe writes and bounded recovery |
| Parallel jobs in one backend | Unique scan folders share labels safely; do not run two writers against one data folder |
| Separate admission and execution limits | Five admitted jobs do not imply five simultaneous probes or model calls |
| Explicit current-network authority | A private range, historical target or known hostname does not establish permission |
| Fresh monitoring and binding | OS-only observations do not authorise a full-binding probe; unknown/changed/delayed checks stop work |
| Evidence before interpretation | Probed service evidence differs from guessed port names; no findings is not proof of safety |
| Deterministic selected rules | Explanations/ML do not invent findings, change severity or establish exploitation |
| Constrained local Ollama | Select validated reviewed alternatives; retain original facts, model provenance and readable fallback |
| Explicit CVE research | Supported product evidence only; related cases and version references are research leads |
| Qualified naming/history | Names, types and old observations are clues; IP alone cannot reliably join devices |
| Separate user annotations | Nicknames and Checked/Need help are personal notes, not verified identity or remediation |
| Recoverable deletion and retention preview | Do not silently purge failed/unreadable evidence; Undo is not secure erasure |
| Independent evaluation conditions | Original, reviewed-fixed and actual model output must not be confounded with interface changes |
| Defer broader scope | Pi-hole deployment, botnet monitoring, credential attacks, automatic isolation and SQLite remain outside current delivery |

Current limitations and acceptance state belong in [verification status](verification-status.md),
not in an old successful-run statement. Software can prepare study materials; it cannot
invent participant data, certify accessibility or validate every IoT product.
