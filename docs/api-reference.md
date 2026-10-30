# Core API reference

Reviewed against route declarations on 29 October 2026. This is the local browser
application's API, not a public remote-scanning service. Read [the workflow](system-workflow.md)
and [current verification](verification-status.md) before interpreting results.

## Session and request boundaries

The server binds to loopback. The private startup URL supplies a bootstrap token
to `POST /api/session`; the browser receives a session cookie and CSRF token.
`GET /api/session` reconnects an existing valid session. Protected reads require
the session; subsequent mutations require the expected origin, JSON content type
and CSRF token. Do not publish bootstrap/session/CSRF values or disable these checks.
The machine-readable schema is `/openapi.json`; external Swagger/ReDoc UI is not enabled.

## Scan lifecycle

| Method and route | Purpose |
| --- | --- |
| `GET /api/status` | Runtime readiness, configured/detected scope, storage and active-job metadata |
| `POST /api/live-scans` | Validate authority/scope/profile and accept a new job; `/api/scans` is also supported |
| `GET /api/scan-starts/{operation_id}` | Recover the outcome of one explicit start intention without resubmitting it |
| `GET /api/running-scans` | Current preparing/running/analysis jobs |
| `GET /api/live-scans/{scan_id}/progress` | Compact polling projection |
| `GET /api/live-scans/{scan_id}` | Saved evidence plus read-only presentation fields |
| `DELETE /api/live-scans/{scan_id}` | Request cancellation; this does not delete the report |
| `POST /api/live-scans/{scan_id}/retry-hosts` | New linked job for eligible unfinished targets only, revalidated against current scope |
| `GET /api/scans` | Compact saved scan summaries |
| `GET /api/scans/{scan_id}` | Saved status, target, policy and coverage summary |

Prefer an operation UUID for each explicit start/retry intention. Unknown POST
outcomes must use recovery reads, not automatic resubmission. Legacy clients without
operation IDs do not gain that guarantee automatically. A terminal collection
outcome can be partial/failed even when its wording preparation completes.

## Saved reports, annotations and research

| Method and route | Purpose |
| --- | --- |
| `GET /api/reports` | Search/filter the saved library before bounded pagination |
| `GET /api/report-capabilities` | Supported report-management capabilities |
| `POST /api/reports/delete` | Explicit recoverable removal; active reports are protected |
| `GET /api/reports/recovery` | Bounded recovery listing |
| `POST /api/reports/restore` | Restore managed receipts without overwriting existing evidence |
| `GET /api/live-scans/{scan_id}/annotations` | Saved report notes and research |
| `PUT /api/live-scans/{scan_id}/title` | Revision-safe personal title |
| `GET /api/live-scans/{scan_id}/nicknames` | Current nickname projection |
| `PUT /api/live-scans/{scan_id}/devices/{device_id}/nickname` | Revision-safe user label |
| `PUT /api/live-scans/{scan_id}/action-checks` | Personal review status; not verified remediation |
| `POST /api/live-scans/{scan_id}/devices/{device_id}/refresh-name` | Explicit bounded name lookup, not another full scan |
| `POST /api/live-scans/{scan_id}/services/{service_id}/cves` | Explicit public software-fingerprint research, stored as annotations |
| `GET /api/live-scans/{scan_id}/share` | Privacy-controlled printable/export projection |
| `GET /api/storage-usage` | On-demand storage observation |

`POST /api/live-scans/{scan_id}/refresh-guidance` re-evaluates saved guidance;
`POST /api/live-scans/{scan_id}/explanations` prepares wording from saved evidence.
Neither starts another device scan. Archived guidance uses
`GET /api/live-scans/{scan_id}/guidance/{name}`.

`GET /api/devices` supplies the bounded inventory, `PUT /api/devices/{device_key}`
updates user inventory annotations, and `GET /api/recent-devices` supplies recent
recorded choices. Missing/ambiguous identity is not silently joined by IP alone.
`GET /api/settings` and `PATCH /api/settings` manage supported settings with revisions.

Use the OpenAPI schema and source models for exact request fields and validation
limits. This summary is not permission to exercise mutation endpoints during an audit.
See [CVE boundaries](cve-references.md), [storage lifecycle](storage-lifecycle.md) and
[backup/recovery](storage-backups.md).
