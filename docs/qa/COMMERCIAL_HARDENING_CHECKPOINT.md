# PizzaShop — Commercial Hardening Checkpoint

## Scope and baseline

- Portfolio Final QA main revision: `1c700e98b02255e71b4b2c792b90c1f07cf13b60`.
- Commercial work branch: `security/commercial-hardening`.
- The original Final QA records, historical results, and approved portfolio release decision are preserved. This checkpoint does not replace those records or claim a new execution of all 125 reconciled historical cases.
- This assessment records the reported COMMERCIAL-01 through COMMERCIAL-04A local validation results. Remote CI results are not yet available.

## Implemented and validated changes

| Area | Evidence / result |
| --- | --- |
| Python dependency remediation | Four direct dependencies updated; Psycopg PostgreSQL driver added; 21 exact application package versions locked. Pilot dependency consistency passed. |
| Django configuration | Active hardcoded Django signing secret removed; deployment profile prepared with environment-based configuration, secure cookies, HTTPS and explicit PostgreSQL/SMTP settings. Configuration validation passed; deployment check had deferred HSTS subdomain/preload warnings. |
| Stripe checkout | Persisted checkout attempt and amount, idempotency key reuse, strict session and amount validation, authorized POST/CSRF initiation and signed webhook handling. Offline functional and security tests passed. |
| PostgreSQL concurrency | Four tests passed: actual row locking, concurrent initiation, concurrent webhook processing, early webhook before Checkout create response. These tests are stored in `order/qa_postgresql.py`. |
| Runtime observability | Scheduler and contact-notification failures now emit fixed diagnostic warnings without logging customer information or exception contents. Eight targeted regression tests passed. |
| CI | Workflow and shared QA runner prepared, with read-only repository permissions and pinned checkout/setup-python action revisions. Both runner suites passed in a fresh Linux environment. Remote GitHub Actions execution remains pending. |

## Automated testing evidence

| Run | Backend | Result |
| --- | --- | --- |
| COMMERCIAL-02D.2 | Temporary SQLite | 79/79 PASS |
| COMMERCIAL-02D.3 | Temporary SQLite | 87/87 PASS |
| COMMERCIAL-02E.4 | Temporary PostgreSQL 17 | 91/91 PASS (repeated successfully) |
| COMMERCIAL-03C | Temporary SQLite | 95/95 PASS |
| COMMERCIAL-03D | Temporary PostgreSQL 17 | 99/99 PASS |
| COMMERCIAL-04A | Fresh Linux environment, temporary SQLite | 95/95 PASS |
| COMMERCIAL-04A | Fresh Linux environment, temporary PostgreSQL 17 | 99/99 PASS |

The latest SQLite and PostgreSQL suites overlap: the PostgreSQL suite includes the 95 shared cases plus four PostgreSQL-specific concurrency cases. These numbers must not be added and presented as unique test cases.

The runs used fictional users, simulated Stripe interactions, in-memory email, dedicated temporary database resources, and application-level connection guards. The PostgreSQL test container and temporary networks were removed after validation. The official PostgreSQL 17 image used for repeatable QA was identified by digest:

`postgres@sha256:b05ed042e6779f57c6a9b67eb475035c254a7ac8b6dfb1280491aa5bd83da3b8`

These runs do not establish production TLS, operational infrastructure, real Stripe test-mode integration, live payments, real SMTP delivery, or deployment readiness.

## Security findings and limitations

- COMMERCIAL-03A audited all 22 installed pilot packages (21 locked packages plus pip), with no skipped packages. One known finding remained: Pillow 13.0.0, CVE-2026-137940 (alias GHSA-rr9w-vmjp-9cg9). The audit listed no fix. No risk acceptance has been granted.
- The same audit reported no known findings for psycopg or psycopg-binary.
- COMMERCIAL-03D Bandit retest reported zero HIGH/MEDIUM findings, zero runtime/configuration findings, and zero remaining targeted B110 findings. The 13 LOW findings were in test or QA configuration code; they remain documented.
- CI files were prepared after the COMMERCIAL-03D static retest. They have been validated by local execution; a subsequent static scan should include the new QA runner.
- The current exact version lock is not a cryptographic package-hash lock. Test images and operating-system dependencies have not been approved as a production image.
- The prior hardcoded development signing key remains in Git history; it must not be reused, and any previously exposed real credential must be rotated as applicable.

## Privacy cleanup evidence

- COMMERCIAL-04C cleared eight sensitive sample fields and four account/identity fields in the commercial environment template. The working local environment was not read or modified.
- COMMERCIAL-04C.1 completed a targeted email audit. The current snapshot scan examined 216 files; the historical scan examined 58 commits and 648 blobs. The known personal email appeared in 31 author/committer records (commits) and two historical blobs, originally associated with the environment template and LICENSE. The history has not been rewritten. Git is configured for a GitHub noreply commit address.
- COMMERCIAL-04C.2 replaced the known personal contact in LICENSE with the owner-approved GitHub profile, leaving ownership and license conditions otherwise unchanged. The post-change scan found no matches for the known personal email within its limited current-file scan scope.
- COMMERCIAL-04C.3 and 04C.4 reviewed three remaining candidate locations. Two setup-document examples and one settings comment were replaced with a reserved example-domain address. The settings Python AST is unchanged. The screenshot candidate was in compressed PNG IDAT bytes, not a confirmed address in metadata or rendered text; the screenshot was left unchanged.
- The targeted scan is not a comprehensive privacy or secret-absence certification. It does not cover OCR, full PDF extraction, unreachable Git objects, external clones, forks, or GitHub PR/cache content. Historical exposure remains open; any history remediation, remote branch integration or publication requires separate owner approval.

## Remaining release-readiness work

- Recheck outstanding dependency advisories; remediate the Pillow finding or formally evaluate and approve any justified compensating controls and residual risk.
- Validate Stripe end to end using a test-mode account, signed webhook delivery, retry/reconciliation behavior, and payment-state checks. Live Stripe mode remains blocked pending approval.
- Validate production infrastructure: PostgreSQL TLS, database roles, real SMTP notifications, HTTPS/reverse proxy and domain-specific HSTS settings.
- Prepare production container/deployment configuration and operational logging, scheduled jobs, monitoring, backup and tested restoration.
- Verify asset provenance, third-party notices and commercial licensing rights; review privacy, allergen and applicable business-information requirements.
- Confirm GitHub Actions checks on the commercial branch; obtain owner approval before any merge or release.
- Prepare administration, installation and buyer-facing demo documentation.

## Checkpoint decision

- Local commercial engineering and regression checkpoint: **PASS (reported local evidence; remote CI pending)**.
- Unrestricted production release: **NO-GO**.
- This is not a production security certification or approval to accept real payments.
- Proposed integration: a separate commercial branch / draft pull request for review and CI; no merge or deployment without approval.
