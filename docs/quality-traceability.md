# Quality requirements and current traceability

Updated 29 October 2026. Q identifiers retain their original meanings. Acceptance
targets are in [the quality plan](quality-plan.md); results are in
[verification status](verification-status.md). Implemented does not mean independently
certified, user-validated or accepted for release. Earlier evidence is preserved in
[traceability history](archive/snapshots/quality-traceability-20261029.md).

| ID | Requirement | Main implementation / verification route | Current boundary |
| --- | --- | --- | --- |
| Q01 | Authorised targets and truthful coverage | Scope/API/supervisor; scope, monitor and interrupted-attempt tests | Focused 29 October tests passed; new live reliability validation pending |
| Q02 | Findings trace to recorded evidence | Parser/risk engine; raw replay and lab checker | Past replay passed; independent representative lab accuracy pending |
| Q03 | Refresh/retry without duplicate scans | Start receipts/dashboard/job lifecycle; API/JS/browser workflows | Existing evidence retained; changed browser acceptance pending |
| Q04 | Bounded recoverable JSON; preserve history | Storage/schema/recovery; storage, backup and hash checks | No automatic expiry or secure-erasure claim |
| Q05 | Bounded queues, processes and model work | Scheduling/runner/analysis; timeout/cancellation tests | No universal latency or sustained-load guarantee |
| Q06 | Usable startup/recovery/Run again | CLI/templates/browser modules; startup and workflow tests | Fresh startup checked 28 October; runtime health is not continuously asserted |
| Q07 | Understand observations, limits and first action | Reviewed wording/UI; controlled views and reader protocol | Generated materials ready for review; no participant results |
| Q08 | Session, CSRF, scope and secret boundaries | Security/configuration/API; negative tests and security gate | No independent security certification; final-source audit pending |
| Q09 | Factual AI, provenance and fallback | Explanation validation; actual-model manifests and replay | Five study views generated; added AI benefit unmeasured |
| Q10 | Packaged app and integrations behave as described | Package verifier and collector tests | Final-source package gate pending; Pi-hole not deployed/evaluated |
| Q11 | Maintainable/reachable modules/assets | Layered source, Ruff, layout/import/asset checks | Passing reachability is not proof every function is necessary |
| Q12 | Explicit platform/install/schema compatibility | Locked environments, wheel verification, storage fixtures | Older platform passes are revision-specific; intended live Ubuntu validation pending |
| Q13 | Names/advertisements do not imply verified identity | Naming/mDNS/classifier; provenance/conflict tests | Device hints remain qualified; no traffic-classifier accuracy claim |
| Q14 | Traceable release and reviewed security checks | Source IDs/locks/CI/package/security artifacts | No new hosted result, publication or independent release approval claimed |

## Literature-review alignment

The agreed scope is bounded service/configuration observation, qualified device
information, deterministic priorities, explicit CVE research and controlled local
plain-language assistance. Botnets, credential attacks, continuous traffic ML and
automatic isolation are background/future work rather than missing current promises.
Use [the recorded implementation plan](archive/records/literature-alignment-implementation-20261029.md) and
[controlled evaluation](controlled-evaluation.md) for the remaining delivery and study work.
