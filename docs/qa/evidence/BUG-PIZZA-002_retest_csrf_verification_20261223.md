# CSRF Verification Evidence

## Evidence identification

| Attribute | Value |
|---|---|
| Evidence ID | EV-002-010 |
| Defect | BUG-PIZZA-002 |
| Related test | ST-PWD-005 |
| Requirements | REQ-013, REQ-022 |
| Execution date | 2026-12-23 |
| Environment | Local QA |
| Settings | `pizzashop.settings_qa` |
| Database | `db_qa.sqlite3` |
| Execution result | PASS |

## Methodology

Django Client with `enforce_csrf_checks=True` was used for four negative scenarios. Each scenario used the existing QA database within an atomic transaction with mandatory rollback and an in-memory email backend. The original email backend was restored. For mismatched CSRF tokens, exactly one character was changed while preserving length. Confirmation scenarios used a programmatically generated valid password reset token and matching candidate password fields. No reset email was required for these scenarios.

## Consolidated results

| Stage | Passed | Result |
|---|---:|---|
| QA configuration and account baseline | 19/19 | PASS |
| Email baseline capture | 5/5 | PASS |
| A: Recovery, missing CSRF token | 13/13 | PASS |
| B: Recovery, mismatched CSRF token | 16/16 | PASS |
| C: Confirmation, missing CSRF token | 22/22 | PASS |
| D: Confirmation, mismatched CSRF token | 25/25 | PASS |
| Email integrity | 6/6 | PASS |
| Final account integrity | 20/20 | PASS |
| **Total** | **126/126** | **PASS** |

## HTTP results

| Scenario | Initial GET | Form GET | POST expected | POST actual | Rejection reason |
|---|---:|---:|---:|---:|---|
| A | — | 200 | 403 | 403 | CSRF token missing |
| B | — | 200 | 403 | 403 | CSRF token from POST incorrect |
| C | 302 | 200 | 403 | 403 | CSRF token missing |
| D | 302 | 200 | 403 | 403 | CSRF token from POST incorrect |

All four scenarios confirmed no email generated in memory, exact password hash and last-login equality before rollback and after rollback, active account, valid current password, and restored email backend. Both confirmation scenarios additionally confirmed a usable password, rejection of the candidate password, a valid reset form, and continued reset-token validity before and after rollback.

## Email integrity

| Attribute | Result |
|---|---|
| Baseline files | 14 |
| Final files | 14 |
| Count difference | 0 |
| Inventory differences | 0 |
| Comparison fields | Name, length, UTC modification timestamp, SHA256 |
| Final SHA256 hashes captured | 14/14 |
| Result | PASS (6/6) |

## Final account and configuration integrity

All 20 independent final checks passed: QA settings, QA database, restored file-based email backend, email directory, email count, CSRF middleware, CSRF cookie name, session cookie name, account email, active account, usable password, current password validity, rejection of previous and original passwords, rejection of both mismatch candidates, rejection of weak and CSRF candidate passwords, unchanged last login, and unchanged reset timeout.

- Last login (UTC): `2026-12-23T10:56:48.751430+00:00` (unchanged).
- Reset timeout: 259200 seconds (unchanged).
- CSRF cookie name: `pizzashop_qa_csrftoken`.
- Session cookie name: `pizzashop_qa_sessionid`.

## Assessment and limitations

All four representative negative scenarios passed. No new defect was identified within this scope. The 126 checks are individual technical checks, not 126 distinct test cases. This is supplemental evidence for ST-PWD-005, not an additional distinct test case or a replacement for historical execution results.

This document is a consolidated summary of reported terminal outputs, not a verbatim raw execution log. Sensitive values are omitted. Testing was local QA only, using the existing QA database with rollback rather than a separate test database. Email delivery through real SMTP was not tested. File comparison confirms the final inventory, not the absence of transient intermediate changes. Exact password hash equality was checked within each scenario; the final independent check verified functional integrity. Rollback does not itself invalidate generated reset tokens. This is not an exhaustive CSRF security audit or production verification.
