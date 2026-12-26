# Defect Reports

## 1. Document Information

| Field                     | Details                                           |
| ------------------------- | ------------------------------------------------- |
| Project                   | Pizzashop                                         |
| Document ID               | DR-PIZZA-001                                      |
| Version | 1.7 |
| Author                    | Marian Nistor                                     |
| Role                      | Software Tester / QA Engineer (Portfolio Project) |
| Created                   | 2026-12-19                                        |
| Last Updated | 2026-12-26 |
| Status | Final QA reconciliation approved for Local QA — documentation integration pending |
| Test Cycle | Cycle 01 + Post-Cycle Retesting + Final QA (Local QA approval recorded) |
| Application Baseline      | 1e1faeb                                           |
| Correction Branch         | `fix/BUG-PIZZA-001`                                 |
| Related Test Plan         | [TEST_PLAN.md](TEST_PLAN.md)                      |
| Related Test Cases        | [TEST_CASES.md](TEST_CASES.md)                    |
| Test Execution            | [TEST_EXECUTION.md](TEST_EXECUTION.md)            |
| Test Summary Report       | [TEST_SUMMARY_REPORT.md](TEST_SUMMARY_REPORT.md)  |
| Reporting Completion Date | 2026-12-19                                        |

### Revision History

| Version | Date       | Author        | Description                                                                                                                          |
| ------- | ---------- | ------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| 1.0     | 2026-12-19 | Marian Nistor | Initial Cycle 01 defect reporting.                                                                                                   |
| 1.1     | 2026-12-21 | Marian Nistor | Documented BUG-PIZZA-003 resolution, retest results, supporting evidence, and updated defect statistics.                             |
| 1.2     | 2026-12-21 | Marian Nistor | Recorded BUG-PIZZA-003 integration into main and successful post-integration automated verification.                                 |
| 1.3     | 2026-12-23 | Marian Nistor | Documented BUG-PIZZA-002 corrective implementation, local QA retesting, regression results, evidence and pending integration status. |
| 1.4 | 2026-12-24 | Marian Nistor | Recorded BUG-PIZZA-002 integration, post-integration regression and closure; preserved historical formal results. |
| 1.5 | 2026-12-24 | Marian Nistor | Recorded BUG-PIZZA-001 local corrective verification, evidence and pending integration. |
| 1.6 | 2026-12-24 | Marian Nistor | Recorded BUG-PIZZA-001 integration, post-integration regression and closure disposition; preserved historical formal results. |
| 1.7 | 2026-12-26 | QA review | Recorded owner-approved Local QA reconciliation and release decision, scope limitations and preserved historical results. |

**Current revision notice:** Owner-approved Final QA reconciliation for application baseline `5b47099bf48be57b872f841ab6020a4f4d389748` (main). Refer to the final QA section for approved Local QA dispositions, evidence limitations and release decision. Earlier baseline, defect, status and metric statements remain historical where superseded. Documentation-only pull request review and integration remain pending.

## 2. Purpose

This document records software defects identified during formal testing of the Pizzashop application.

Each defect report should provide sufficient information to reproduce, investigate, prioritize, resolve, and retest the reported issue.

## 3. Defect Identification Convention

Defects are identified using the following convention:

`BUG-PIZZA-NNN`

Identifiers are unique, sequential, and must not be reused.

## 4. Defect Severity

| Severity | Description                                                                    |
| -------- | ------------------------------------------------------------------------------ |
| Critical | Essential functionality unavailable, severe security issue, or major data loss |
| High     | Significant functionality affected with substantial business impact            |
| Medium   | Partial functionality affected or noticeable usability issue                   |
| Low      | Minor visual, cosmetic, or documentation issue                                 |

## 5. Defect Priority

| Priority | Description                   |
| -------- | ----------------------------- |
| P1       | Immediate resolution required |
| P2       | High-priority resolution      |
| P3       | Normal resolution priority    |
| P4       | Low-priority resolution       |

Severity represents the impact of a defect, while priority represents the urgency of its resolution.

## 6. Defect Lifecycle

| Status                              | Description                                                                      |
| ----------------------------------- | -------------------------------------------------------------------------------- |
| New                                 | Defect reported                                                                  |
| Open                                | Defect accepted for investigation                                                |
| In Progress                         | Resolution work has started                                                      |
| Fixed                               | A correction has been implemented                                                |
| Retest                              | Correction is ready for verification                                             |
| Reopened                            | Defect remains reproducible after retesting                                      |
| Retest Passed – Pending Integration | Local verification passed; integration and post-integration verification pending |
| Closed                              | Correction integrated and verified successfully within the defined QA scope      |
| Deferred                            | Resolution postponed                                                             |
| Rejected                            | Report not accepted as a valid defect                                            |
| Duplicate                           | Defect already reported                                                          |

## 7. Defect Summary

| Metric                 | Count |
| ---------------------- | ----: |
| Total Reported Defects |     3 |
| Critical Severity      |     0 |
| High Severity          |     2 |
| Medium Severity        |     1 |
| Low Severity           |     0 |
| Unresolved Defects | 1 |
| Closed Defects | 2 |

### Defect Priority Distribution

| Priority | Count |
| -------- | ----: |
| P1       |     1 |
| P2       |     1 |
| P3       |     1 |
| P4       |     0 |
| Total    |     3 |

### Defect Lifecycle Summary

| Status                              | Count |
| ----------------------------------- | ----: |
| New                                 |     1 |
| Retest Passed – Pending Integration | 0 |
| Open                                |     0 |
| In Progress                         |     0 |
| Fixed                               |     0 |
| Retest                              |     0 |
| Reopened                            |     0 |
| Closed | 2 |
| Deferred                            |     0 |
| Rejected                            |     0 |
| Duplicate                           |     0 |

All three reported defects remained unresolved at the end of Cycle 01 on 2026-12-19.

BUG-PIZZA-003 was closed on 2026-12-21. BUG-PIZZA-002 passed local retesting on 2026-12-23 and post-integration verification on 2026-12-24. Only BUG-PIZZA-001 remains open (New).

## 8. Defect Register

| Defect ID     | Title                                                          | Test Case   | Severity | Priority | Status                              |
| ------------- | -------------------------------------------------------------- | ----------- | -------- | -------- | ----------------------------------- |
| BUG-PIZZA-001 | Applied discount code cannot be removed from the shopping cart | TC-DISC-005 | Medium   | P3       | New                                 |
| BUG-PIZZA-002 | Password recovery page fails to load                           | TC-PWD-001  | High     | P2       | Closed |
| BUG-PIZZA-003 | Unauthorized access to customer order details                  | TC-ORD-005  | High     | P1       | Closed                              |

BUG-PIZZA-001 prevented completion of one planned discount code test case.

BUG-PIZZA-002 caused one failed test case and blocked five additional password recovery test cases.

BUG-PIZZA-003 caused one failed access control test case.

Detailed reproduction steps, expected results, actual results and supporting observations are provided in the individual defect reports below.

## 9. Defect Report Template

The following template will be used for individual defect reports.

### Defect Information

| Field               | Details       |
| ------------------- | ------------- |
| Defect ID           | Pending       |
| Title               | Pending       |
| Related Test Case   | Pending       |
| Requirement ID      | Pending       |
| Module              | Pending       |
| Severity            | Pending       |
| Priority            | Pending       |
| Status              | New           |
| Reported By         | Marian Nistor |
| Reported Date       | Pending       |
| Application Version | Pending       |
| Environment         | Pending       |
| Reproducibility     | Pending       |

### Template Preconditions

Document the required application state and test data.

### Template Steps to Reproduce

1. Document the first reproduction step.
2. Document subsequent reproduction steps.
3. Identify the action that triggers the defect.

### Template Expected Result

Describe the expected application behavior.

### Template Actual Result

Describe the observed application behavior.

### Template Evidence

Provide links to relevant screenshots or sanitized logs.

### Additional Information

Document relevant observations, dependencies, and limitations.

### Resolution and Retest

Record the implemented correction and subsequent verification results.

## 10. Reporting Rules

- Report reproducible defects with clear and objective descriptions.
- Assign severity and priority independently.
- Link defects to related test cases and requirements.
- Avoid duplicate defect reports.
- Preserve original observations during retesting.
- Remove sensitive information from evidence.
- Distinguish confirmed defects from unverified observations.
- Do not classify environmental blockers as application defects without investigation.

## 11. Current Status

Defect identification and reporting activities for Cycle 01 were completed on 2026-12-19.

Three defects were documented:

- One Medium-severity functional and usability defect.
- One High-severity functional defect.
- One High-severity security defect.

The reported defects were originally associated with two failed and six blocked formal test cases.

Following the corrective activities on 2026-12-21 and 2026-12-23, the current defect resolution status is:

| Defect ID     | Severity | Priority | Status                              |
| ------------- | -------- | -------- | ----------------------------------- |
| BUG-PIZZA-001 | Medium   | P3       | New                                 |
| BUG-PIZZA-002 | High     | P2       | Closed |
| BUG-PIZZA-003 | High     | P1       | Closed                              |

BUG-PIZZA-003 was resolved through server-side order authorization controls and verified through confirmation testing and targeted regression testing in the isolated QA environment.

The verification activities included:

- 11 automated tests passed.
- 9 manual tests passed.
- Successful Stripe Sandbox payment verification.
- Successful payment status persistence verification in the QA database.

BUG-PIZZA-002 passed local confirmation and regression on 2026-12-23 and post-integration regression on 2026-12-24.

BUG-PIZZA-001 requires clarification of the intended discount code removal and replacement behavior.

**Defect Reporting Status:** Completed — Cycle 01.

**Defect Resolution Status:** Partially Completed — 2 of 3 defects closed.

**Defect Closure Rate:** 66.67% (2 of 3).

**Defects with Verified Corrections:** 66.67% (2 of 3, both closed).

**Release Integration Status:** BUG-PIZZA-003 integrated via PR #1; BUG-PIZZA-002 integrated via PR #3. Both passed post-integration QA verification.

**Release Recommendation:** NO-GO for unrestricted production release.

BUG-PIZZA-001 requires requirement clarification, corrective implementation, confirmation and regression testing. Expanded formal execution remains 91.20% (114/125); historical Cycle 01 results remain unchanged.

For the consolidated quality assessment, refer to
[TEST_SUMMARY_REPORT.md](TEST_SUMMARY_REPORT.md).

## BUG-PIZZA-001 — Applied discount code cannot be removed from the shopping cart

| Field           | Details                               |
| --------------- | ------------------------------------- |
| Bug ID          | BUG-PIZZA-001                         |
| Module          | Shopping Cart / Discount Codes        |
| Requirement     | REQ-005                               |
| Related Test    | EXP-DISC-001, TC-DISC-005             |
| Reported By     | Marian Nistor                         |
| Reported Date   | 2026-12-19                            |
| Environment     | Isolated QA Environment               |
| Category        | Functional / Usability                |
| Severity        | Medium (Proposed)                     |
| Priority        | P3 (Proposed)                         |
| Status          | New                                   |
| Reproducibility | Reproduced during exploratory testing |

### Preconditions

- The application is running in the isolated QA environment.
- The user is authenticated.
- A valid discount code, QA10, has been applied.

### Steps to Reproduce

1. Open the shopping cart.
2. Verify that discount code QA10 is active.
3. Remove all products from the shopping cart.
4. Add a new product.
5. Open the shopping cart again.
6. Attempt to remove or replace the applied discount code.

### Expected Result

The user should have an accessible method to remove or replace an applied discount code, subject to confirmation of the intended business requirements.

### Actual Result

The previously applied discount remains active after removing all products, adding new products, and refreshing the page.

No option to remove or replace the discount code is visible in the shopping cart.

### Impact

The user has limited control over the applied discount and may be unable to select a different promotional offer directly from the shopping cart.

### Workaround

Log out and log in again to reset the applied discount.

### Evidence

- EXP-DISC-001_discount_persistence_20261219.png (capture available; repository storage pending confirmation).

### Resolution

Pending requirement clarification and technical investigation.

### Root Cause Analysis — BUG-PIZZA-001

Technical investigation identified the following contributing factors:

- The discount application form in `templates/cart/cart_detail.html` is conditionally rendered only when no valid discount is active.
- The `remove()` method in `cart/cart.py` removes individual cart items without resetting the discount session value.
- The `clear()` method resets the discount session value, but removing individual products does not invoke this method.
- The `apply_discount_code()` method supports replacing an existing discount at backend level, but the shopping cart interface does not expose this functionality while a valid discount is active.
- No dedicated discount removal endpoint was identified during the source code investigation.

**Technical root cause:** Confirmed.

**Business requirement clarification:** Pending.

### Proposed Resolution — BUG-PIZZA-001

- Provide a dedicated option to remove an applied discount code.
- Allow users to replace an existing discount code.
- Recalculate the cart total after discount removal or replacement.
- Clarify the expected discount persistence behavior when the shopping cart becomes empty.
- Perform confirmation testing and regression testing after implementation.

No application changes have been made during this investigation.

## BUG-PIZZA-002 — Password recovery page fails to load

| Field           | Details                                                      |
| --------------- | ------------------------------------------------------------ |
| Bug ID          | BUG-PIZZA-002                                                |
| Title           | Password recovery page fails to load due to missing template |
| Requirement ID  | REQ-013                                                      |
| Test Case ID    | TC-PWD-001                                                   |
| Module          | Password Recovery                                            |
| Category        | Functional                                                   |
| Severity        | High                                                         |
| Priority        | P2                                                           |
| Status          | Closed                          |
| Reported By     | Marian Nistor                                                |
| Date Reported   | 2026-12-19                                                   |
| Environment     | Local QA — Django 6.0.7, Python 3.14.5, Google Chrome        |
| Reproducibility | Reproduced on 2026-12-23 before correction                   |
| Retest Date     | 2026-12-23                                                   |
| Retest Result   | Passed within verified local QA scope                        |

### Steps to Reproduce — BUG-002

1. Open the Pizzashop application.
2. Navigate to the login page.
3. Click the forgot password link.
4. Observe the resulting page.

### Expected Result — BUG-002

The password recovery page loads successfully and allows the user to enter an email address to request a password reset.

### Actual Result — BUG-002

The application displays an unhandled Django TemplateDoesNotExist exception. The password recovery form is unavailable.

### Error Details

`TemplateDoesNotExist: accounts/password_reset_form.html`

### Impact — BUG-002

Users cannot initiate password recovery through the standard application interface.

### Root Cause Analysis — BUG-002

The password recovery URL configuration references six custom templates that are missing from the application's `templates/accounts/` directory.

Missing templates:

- `password_reset_form.html`
- `password_reset_email.txt`
- `password_reset_subject.txt`
- `password_reset_done.html`
- `password_reset_confirm.html`
- `password_reset_complete.html`

The missing form template causes an unhandled `TemplateDoesNotExist` exception when the password recovery page is accessed.

The investigation confirmed that the required templates are absent from the expected directory. Git history inspection returned no records for the missing password reset form template.

**Technical Root Cause:** Confirmed.

**Historical Cause:** Not established.

**Impact:** The standard password recovery workflow is unavailable. Downstream password reset operations are also affected by missing template dependencies.

### Evidence — BUG-002

`docs/qa/evidence/BUG-PIZZA-002_password_reset_template_missing_20261219.png`

EV-002-001: Original defect screenshot unavailable; the filename above is a historical reference, not a verified file. Before correction, the local QA reproduction returned HTTP 500 for GET `/cont/parola-uitata/` on 2026-12-23. The exception was `TemplateDoesNotExist: accounts/password_reset_form.html`. This observation is recorded from the reproduction session; no original screenshot is reconstructed.

### Proposed Resolution

Restore or implement the required password recovery templates, verify the URL configuration, and perform confirmation and regression testing.

### Implemented Resolution — BUG-002

**Correction Date:** 2026-12-23

**Development Branch:** `fix/BUG-PIZZA-002`

**Branch Baseline:** `c2dc25b`

Implemented the six missing templates under `templates/accounts/`, covering the recovery form, email body and subject, generic request confirmation, new password form and completion page. Existing Django password reset views and URL configuration were retained. The templates provide CSRF-protected forms, validation feedback, generic confirmation for eligible or unknown accounts, and an invalid/expired/used-link response. Added 15 automated tests in `accounts/tests.py`. No database schema changes were required.

### Confirmation Testing — BUG-002

Testing used `pizzashop.settings_qa`, Django 6.0.7, Python 3.14.5, local SQLite and file-based email capture. Automated tests used an isolated in-memory test database and in-memory email backend.

| Formal case | Cycle 01 | Local QA retest | Scope                                                          |
| ----------- | -------- | --------------- | -------------------------------------------------------------- |
| TC-PWD-001  | Fail     | PASS (adapted)  | Recovery form and captured reset email                         |
| TC-PWD-002  | Blocked  | PASS (adapted)  | Unknown email, generic confirmation, no generated reset email  |
| TC-PWD-003  | Blocked  | PASS            | Successful reset, old password rejected, new password accepted |
| TC-PWD-004  | Blocked  | PASS            | Invalid token rejected                                         |
| TC-PWD-005  | Blocked  | PASS            | Previously used token rejected                                 |
| TC-PWD-006  | Blocked  | PASS            | Mismatched passwords rejected                                  |

All six retests passed within local QA scope. TC-PWD-001 and TC-PWD-002 used file-based capture instead of real SMTP delivery. Historical Cycle 01 outcomes are preserved.

### Supplementary Testing — BUG-002

| Scenario                          | Result | Automated references |
| --------------------------------- | ------ | -------------------- |
| ST-PWD-001 — Empty email          | PASS   | AT-PWD-008           |
| ST-PWD-002 — Invalid email format | PASS   | AT-PWD-009           |
| ST-PWD-003 — Weak password        | PASS   | AT-PWD-010           |
| ST-PWD-004 — Expired token        | PASS   | AT-PWD-011           |
| ST-PWD-005 — CSRF protection      | PASS   | AT-PWD-012–015       |

Five supplementary scenarios passed (40/40 checkpoints). Additional CSRF evidence verification passed 126/126 technical checks, including four rejected POST scenarios with HTTP 403 and account integrity checks. Expiry was tested using controlled token timestamps; the configured timeout was 259200 seconds. These scenarios and checkpoints are separate from the formal case inventory.

### Automated Regression — BUG-002

| Execution         | Passed | Duration (seconds) |
| ----------------- | -----: | -----------------: |
| Initial targeted  |  15/15 |              9.801 |
| Initial full      |  26/26 |             19.023 |
| Evidence targeted |  15/15 |             10.492 |
| Evidence full     |  26/26 |             22.150 |

All four executions passed with no failures or errors. There were 26 distinct automated tests (15 password recovery and 11 order authorization) and 82 successful individual executions. Repeated executions and technical checkpoints are not additional distinct tests. No new application defects were confirmed in the verified scope. The five additional formal order/payment cases remain Not Run; mocked Stripe regression does not constitute a new Sandbox payment execution.

### Retest Evidence Register — BUG-002

| Evidence ID | Evidence                                                                                 | Test references                |
| ----------- | ---------------------------------------------------------------------------------------- | ------------------------------ |
| EV-002-001  | Original screenshot unavailable                                                          | TC-PWD-001                     |
| EV-002-002  | [Recovery form](evidence/BUG-PIZZA-002_retest_recovery_form_20261223.png)                | TC-PWD-001; AT-PWD-001         |
| EV-002-003  | [Generic confirmation](evidence/BUG-PIZZA-002_retest_generic_confirmation_20261223.png)  | TC-PWD-001–002; AT-PWD-002–003 |
| EV-002-004  | [Successful reset](evidence/BUG-PIZZA-002_retest_successful_password_reset_20261223.png) | TC-PWD-003; AT-PWD-004         |
| EV-002-005  | [Invalid token](evidence/BUG-PIZZA-002_retest_invalid_token_20261223.png)                | TC-PWD-004; AT-PWD-005         |
| EV-002-006  | [Used token](evidence/BUG-PIZZA-002_retest_used_token_20261223.png)                      | TC-PWD-005; AT-PWD-006         |
| EV-002-007  | [Mismatched passwords](evidence/BUG-PIZZA-002_retest_mismatched_passwords_20261223.png)  | TC-PWD-006; AT-PWD-007         |
| EV-002-008  | [Weak password (sanitized)](evidence/BUG-PIZZA-002_retest_weak_password_20261223.png)    | ST-PWD-003; AT-PWD-010         |
| EV-002-009  | [Expired token](evidence/BUG-PIZZA-002_retest_expired_token_20261223.png)                | ST-PWD-004; AT-PWD-011         |
| EV-002-010  | [CSRF verification](evidence/BUG-PIZZA-002_retest_csrf_verification_20261223.md)         | ST-PWD-005; AT-PWD-012–015     |
| EV-002-011  | [Targeted regression](evidence/BUG-PIZZA-002_retest_targeted_regression_20261223.md)     | AT-PWD-001–015                 |
| EV-002-012  | [Full regression](evidence/BUG-PIZZA-002_retest_full_regression_20261223.md)             | AT-PWD-001–015; AT-ORD-001–011 |

Eleven of twelve registered references are available (91.67%). All eleven available files passed local SHA256 verification and format review; total verified size was 656995 bytes. Evidence screenshots were collected during supplemental verification and are not represented as original Cycle 01 captures. ST-PWD-001 and ST-PWD-002 have no dedicated screenshots; automated evidence is available. Screenshots alone do not establish every associated test assertion.

### Limitations and Final Retest Assessment — BUG-002

- Real SMTP delivery, production behavior, comprehensive security testing and code coverage were not verified.
- Weak password testing exercised minimum length, common-password and numeric validators; comprehensive similarity validation was not established.
- Generic confirmation was verified for visible behavior, not timing-based account enumeration resistance.
- The original defect screenshot remains unavailable. Two historical sanitized screenshots are deferred separately.
- Comprehensive RTM semantic review remains pending. Supplementary and automated mappings do not change the 125 formal cases or 179 formal associations.
- Integration and post-integration QA verification completed on 2026-12-24; independent review and CI verification were not established.

**Confirmation Testing:** PASSED within local QA scope.

**Targeted and Full Automated Regression:** PASSED.

**Retest Conclusion:** The original password recovery failure is no longer reproducible in the verified scenarios.

**Current Defect Status:** Closed.

**Closure Date:** 2026-12-24.

**Release Recommendation:** NO-GO.

## BUG-PIZZA-003 — Unauthorized access to customer order details

| Field           | Details                                               |
| --------------- | ----------------------------------------------------- |
| Defect ID       | BUG-PIZZA-003                                         |
| Requirement ID  | REQ-015, REQ-022                                      |
| Test Case ID    | TC-ORD-005                                            |
| Module          | Order Tracking                                        |
| Category        | Security                                              |
| Vulnerability   | IDOR / Broken Access Control                          |
| Classification  | CWE-639                                               |
| Severity        | High                                                  |
| Priority        | P1                                                    |
| Status          | Closed                                                |
| Reported By     | Marian Nistor                                         |
| Date Reported   | 2026-12-19                                            |
| Environment     | Local QA — Django 6.0.7, Python 3.14.5, Google Chrome |
| Reproducibility | Reproduced                                            |
| Resolution Date | 2026-12-21                                            |
| Retest Date     | 2026-12-21                                            |
| Retest Result   | Passed in verified scenarios                          |

### Steps to Reproduce — BUG-003

1. Create a test order.
2. Record the order ID and its tracking URL.
3. Log out of the application.
4. Open a separate unauthenticated browser session.
5. Navigate directly to `/order/5/`.
6. Observe the displayed order information.

### Expected Result — BUG-003

The application must prevent unauthorized access to
customer order details.

Only authorized users or guests with a valid secure
order-tracking mechanism should be allowed access.

### Actual Result — BUG-003

An unauthenticated visitor can access customer order
details using a predictable numeric order ID.

The application displays customer name, phone number,
delivery address, ordered products, order total,
payment method and order status.

### Impact — BUG-003

- Unauthorized disclosure of customer information.
- Potential exposure of personal data.
- Potential enumeration of customer orders.
- Privacy and data protection risks.
- Violation of access control requirements.

### Root Cause Analysis — BUG-003

The previously reviewed `order_detail` view retrieves
orders by their numeric ID without an explicit
ownership or authorization check.

Additional authorization mechanisms should be
reviewed to confirm the complete root cause.

### Proposed Resolution — BUG-003

- Implement server-side order ownership validation.
- Restrict access to authorized users.
- Implement secure tracking tokens for guest orders.
- Return HTTP 403 or 404 for unauthorized requests.
- Review authorization on related payment endpoints.
- Perform confirmation and regression testing.

### Evidence — BUG-003

- `evidence/BUG-PIZZA-003_unauthenticated_access.png`

### Implemented Resolution — BUG-003

**Resolution Date:** 2026-12-21

**Development Branch:** `fix/BUG-PIZZA-003`

The following corrective changes were implemented:

- Introduced a centralized server-side order authorization helper in `order/views.py`.
- Restricted registered customer order access to the authenticated order owner.
- Implemented session-based authorization for guest orders.
- Stored newly created guest order IDs in the originating browser session.
- Applied authorization checks to the order detail, payment initiation, and payment confirmation endpoints.
- Returned HTTP 404 for unauthorized order access to avoid disclosing order existence.
- Added 11 automated tests in `order/tests.py`.

### Implementation Considerations — BUG-003

Session-based authorization was implemented instead of the originally proposed guest tracking tokens.

Guest customers can access their orders only while the authorized session remains available. Guest orders created before the correction are not automatically associated with an authorized session.

No database schema changes or migrations were required.

### Retest Status — BUG-003

**Retest Date:** 2026-12-21

**Environment:** Isolated QA Environment

**Automated Test Results:** 11 passed, 0 failed.

**Manual Test Results:** 9 passed, 0 failed.

| Scenario                                                                 | Result |
| ------------------------------------------------------------------------ | ------ |
| Authorized customer accesses own order                                   | PASS   |
| Authenticated customer attempts to access another customer's order       | PASS   |
| Unauthenticated visitor attempts to access a registered customer's order | PASS   |
| Guest customer creates and accesses own order                            | PASS   |
| Separate browser session attempts to access a guest order                | PASS   |
| Unauthorized payment initiation attempt                                  | PASS   |
| Unauthorized payment confirmation attempt                                | PASS   |
| Authorized Stripe Sandbox payment workflow                               | PASS   |
| Unauthorized payment confirmation attempt for a paid online order        | PASS   |

The Stripe Sandbox payment workflow was successfully verified for order #9, including payment confirmation and database verification of the paid status.

**Confirmation Testing:** PASSED.

**Targeted Regression Testing:** PASSED.

**Retest Conclusion:** The reported unauthorized order access vulnerability is no longer reproducible in the verified scenarios.

**Final Defect Status:** Closed.

**Closure Date:** 2026-12-21.

**Release Integration:** Completed on 2026-12-21 through Pull Request #1, merge commit 6d0b094. Post-integration verification passed: 11/11 automated tests and zero Django system check issues.

### Retest Evidence — BUG-003

- [Unauthorized payment confirmation blocked — HTTP 404](evidence/BUG-PIZZA-003_retest_unauthorized_payment_confirmation_20261221.png)

The additional confirmation test verified that an unauthenticated visitor cannot access the payment confirmation endpoint of a paid online order.

The request did not include a Stripe session ID. Comprehensive Stripe session manipulation testing was outside the scope of this retest.

## BUG-PIZZA-002 — Post-integration verification and closure (2026-12-24)

| Item | Result |
| --- | --- |
| Corrective commit | `4a1019b3ddeb34db3b5d7811ed7b39dcfd7c2199` |
| Implementation pull request | [PR #3](https://github.com/mariannistor81/pizza-shop/pull/3), merged into main |
| Integrated application commit | `e623f53b5ab7c8834c7aaa1706f3c4178e9e6a7b` |
| Documentation branch | `docs/BUG-PIZZA-002-integration` |
| QA system check | PASS, zero issues |
| Pre-commit full regression | 26/26 PASS, exit code 0 |
| Post-integration full regression | 26/26 PASS, exit code 0, 19.016 seconds |
| Post-integration repository | Clean; local main matched origin/main |
| Defect disposition | Closed within verified local QA scope, 2026-12-24 |

The four historical BUG-PIZZA-002 automated runs remain 82/82 executions in 61.466 seconds. Including the two additional full runs, cumulative results are 134/134 executions across six runs and 26 distinct tests (15 password recovery, including four CSRF tests, and 11 order authorization). The pre-commit duration is not recorded here; no cumulative six-run duration is asserted. Historical formal execution remains 114/125 (91.20%), with 112 Pass, two Fail, six Blocked and five Not Run; historical pass rate is 98.25%. The 125 formal cases, 22 requirements and 179 formal associations are unchanged.

BUG-PIZZA-001 remains New (Medium); BUG-PIZZA-002 and BUG-PIZZA-003 are Closed (High). Closure and verified correction rates are both 2/3 (66.67%). The reported register contains no unresolved Critical or High defect; this does not establish absence of undiscovered defects. Release remains **NO-GO**, including because expanded formal execution is below 95% and outstanding verification remains.

Consolidated physical integrity passed 56/56; automated documentation checks initially passed 116/119, with three extraction failures reconciled by 9/9 corrective checks (the document ID TC-PIZZA-001 was not a formal case). Prior reviews were reused; no independent comprehensive semantic audit or CI approval is claimed. Real SMTP, production, comprehensive security and code coverage remain unverified; Stripe automated interactions were mocked. Three pre-existing djLint H021 findings in login.html remain outside scope. Historical evidence inventory remains 11 available of 12 references; no new evidence file is claimed for the two additional runs. This revision records the closure decision; its own publication and formal approval are separate activities.

## BUG-PIZZA-001 — Local corrective verification (2026-12-24)

**Current status: Retest Passed – Pending Integration.** This section supersedes earlier point-in-time BUG-PIZZA-001 status and outstanding-action statements; historical records are retained. BUG-PIZZA-002 and BUG-PIZZA-003 remain Closed. Verified corrective progress is 3/3 (100%); formal closure remains 2/3 (66.67%). No corrective commit, merge or post-integration verification is claimed.

| Item | Result |
| --- | --- |
| Correction branch | `fix/BUG-PIZZA-001` |
| Branch baseline | `1099bdd` |
| Local QA | Django QA settings; SQLite; browser at 127.0.0.1:8001 |
| Targeted automated run | 24/24 PASS, 0.287 s, exit 0 |
| Full automated run | 50/50 PASS, 20.795 s, exit 0; zero system-check issues |
| Cumulative automated | 74/74 executions, 21.082 s, 50 distinct tests |
| Manual confirmation | 9/9 PASS, tester-reported |
| Approved acceptance criteria | 8/8 verified within executed scope |
| Supplementary screenshots | 4/4 visually verified |
| New confirmed defects | None reported |

Historical Cycle 01 metrics remain 114 executed, 112 Pass, two Fail, six Blocked, five Not Run; expanded execution 114/125 (91.20%), historical pass rate 98.25%. The 125 formal cases, 22 requirements and 179 formal associations remain unchanged. **Release: NO-GO** (expanded formal execution below 95%; outstanding verification and integration). No full formal regression, production validation, live SMTP or new live Stripe verification is claimed. Automated Stripe interactions are mocked. No code coverage or independent comprehensive semantic audit is claimed.

### Reproduction and correction

EXP-DISC-001 was reproduced before correction: missing removal endpoint, hidden replacement control, and discount retained after last item removal. Four baseline checks passed (valid application, repeated application, invalid replacement preservation, partial removal preservation); three expected defect manifestations reproduced, zero unexpected outcomes. Transaction rollback was verified. REP-OBS-001: template rendering without request context produced a CSRF warning; this was a harness limitation, not an application defect.

Business requirements AC-001–008 were approved on 2026-12-24. `cart/cart.py` now clears the discount on last-item removal, exposes explicit removal, and rejects application to an empty cart. `cart/views.py` and `cart/urls.py` provide a POST removal endpoint; the template supplies CSRF protection and replacement/removal controls. AJAX quantity/removal responses and the template update the fixed discount amount. RCA-OBS-001 is a preventive display correction, not a separately reproduced defect. No schema migration or order module change was required. Static implementation checks passed (11/11); Django check and migration check passed. Five modified files including `cart/tests.py` were reported (449 insertions, 7 deletions).

TRACE-OBS-001: the historical BUG-PIZZA-001 association with TC-DISC-005 is contextual; that formal case tests repeated application, not explicit removal. EXP-DISC-001 and ST-DISC-001 provide removal confirmation; ST-DISC-004 and AT-DISC-003 support repeated-application regression. ST-DISC-004 used QADISC20 rather than the formal QA10 fixture; no exact formal TC-DISC-005 rerun is claimed. Formal case definitions and historical outcomes are retained.

### Approved acceptance criteria and corrective traceability

| ID | Criterion | AT-DISC suffixes | ST-DISC suffixes | Result |
| --- | --- | --- | --- | --- |
| AC-001 | Explicit removal | 004, 005, 017 | 001 | PASS |
| AC-002 | Valid replacement | 006, 017 | 002 | PASS |
| AC-003 | Invalid replacement preserves valid code | 007–010, 024 | 003 | PASS |
| AC-004 | Immediate recalculation | 004, 006, 018–020 | 001, 002, 005, 006, 009 | PASS |
| AC-005 | Empty cart reset | 011, 012, 014 | 007 | PASS |
| AC-006 | Partial removal preserves discount | 013 | 005 | PASS |
| AC-007 | Session isolation | 015 | 008 | PASS |
| AC-008 | POST and CSRF protection | 016, 021–024 | Not required | PASS |

### Evidence inventory

EV-001: historical original capture referenced as EXP-DISC-001_discount_persistence_20261219.png; availability not independently confirmed.

| ID | File | Subtotal RON | Calculated discount RON | Displayed total RON | Resolution |
| --- | --- | ---: | ---: | ---: | --- |
| EV-002 | [BUG-PIZZA-001_retest_discount_applied_20261224.png](evidence/BUG-PIZZA-001_retest_discount_applied_20261224.png) | 75.00 | 7.50 | 67.50 | 1920 × 1032 |
| EV-003 | [BUG-PIZZA-001_retest_discount_removed_20261224.png](evidence/BUG-PIZZA-001_retest_discount_removed_20261224.png) | 75.00 | 0.00 | 75.00 | 1920 × 1032 |
| EV-004 | [BUG-PIZZA-001_retest_valid_replacement_20261224.png](evidence/BUG-PIZZA-001_retest_valid_replacement_20261224.png) | 75.00 | 15.00 | 60.00 | 1920 × 1032 |
| EV-005 | [BUG-PIZZA-001_retest_invalid_replacement_20261224.png](evidence/BUG-PIZZA-001_retest_invalid_replacement_20261224.png) | 75.00 | 15.00 | 60.00 | 1920 × 1032 |

EV-002–005 show the same Platou Festin Romanesc, quantity one, and local QA URL. EV-003 shows removal success and restored total; EV-004 shows QADISC20; EV-005 shows unknown-code error and preserved QADISC20. No sensitive personal data was identified in visible content. The invalid input itself is not visible.

EV-006–012: dedicated screenshots not captured; IDs reserved, no files claimed.

- EV-013: [targeted execution summary](evidence/BUG-PIZZA-001_retest_targeted_regression_20261224.md) (aggregate only).
- EV-014: [full regression log](evidence/BUG-PIZZA-001_full_regression_20261224.txt) (50 individual passing tests).

Six files available in this package; original evidence availability remains unconfirmed. QA codes were verified as EXISTING after an initial interactive-shell indentation error; do not delete them automatically.

### Remaining controls

Validate documentation and evidence installation, review exact Git scope and whitespace, perform pre-commit verification as appropriate, commit and integrate through the review workflow, then verify the integrated main baseline and record closure separately. Revision approval remains pending. Historical five Not Run formal cases and broader release verification remain outstanding.

## BUG-PIZZA-001 — Integration and closure record (2026-12-24)

**Defect disposition: Closed — post-integration verification passed.** This record supersedes all earlier point-in-time defect statuses, counts and pending integration actions. Publication and approval of this documentation revision remain pending; formal closure is effective upon its approved integration. BUG-PIZZA-002 and BUG-PIZZA-003 remain Closed.

| Verification | Result |
| --- | --- |
| Corrective commit | `141014c39a5210de89942e9c883847176348c872` |
| Integration PR | [#5](https://github.com/mariannistor81/pizza-shop/pull/5) |
| Merge commit | `5966a3d953820954df81300062f9fc9c1a167fb4` |
| Integration date | 2026-12-24 16:10:18 EET |
| Main synchronization, ancestry and tree equality | PASS |
| Integrated scope | 17/17 files; +1065 / -19 |
| Documentation and evidence integrity | 12/12 PASS (11 exact, one LF-normalized) |
| Pre-commit validation | 102/102 reconciled (101 initial passes plus corrected D05) |
| Post-integration regression | 50/50 PASS, 20.980 s, exit 0 |
| Django system check | Zero issues |
| Working tree | Clean |
| BUG-PIZZA-001 cumulative automated executions | 124/124 PASS, 42.062 s across three runs |
| Project cumulative automated executions | 280/280 PASS (22 + 134 + 124) |
| Distinct automated tests | 50 (24 cart, 15 password recovery, 11 order authorization) |
| Corrective solutions integrated and verified | 3/3 (100%) |
| Defect closure after publication of this revision | 3/3 (100%); zero open defects in the identified register |
| Release recommendation | NO-GO |

DOC-OBS-003 was resolved before commit: AT-DISC-002 was added to the RTM AC-004 and ST-DISC-006 mappings; all 24 automated references were verified. AT-DISC-002 supports fixed-discount calculation, while AT-DISC-018/019 verify AJAX recalculation. GIT-OBS-001 was resolved by byte comparison: the full regression log differs from the original archive only by CRLF-to-LF normalization. Repository log SHA-256: `4E9E608B584D1D3800D24A788132B358D768E89A1C8281DE6A3205D75B2D3771`.

The post-integration log `BUG-PIZZA-001_post_integration_20261224.txt` was reviewed in full and retained externally; no additional repository evidence file is claimed in this six-document revision. All 50 individual tests passed using an in-memory SQLite test database. No GitHub CI checks or independent reviews were reported. Manual confirmation remains 9/9 tester-reported, and acceptance criteria remain 8/8 verified within scope. No new manual or live Stripe execution is claimed.

Historical Cycle 01 results remain unchanged: 125 formal cases, 22 requirements, 179 associations, 114 executed (112 Pass, 2 Fail), 6 Blocked and 5 Not Run. Expanded formal execution remains 91.20%, below the 95% threshold; historical pass rate remains 98.25%. Corrective executions are not substituted for formal execution metrics. No exact formal TC-DISC-005 rerun, comprehensive code coverage, production validation, live SMTP or independent semantic audit is claimed. Release remains **NO-GO** pending outstanding formal execution and release verification. Absence of open identified defects does not establish absence of undiscovered defects.

Remaining actions: validate and publish this documentation-only revision, synchronize main and safely remove temporary branches. No further automated regression is planned for an exclusively documentation-only integration with unchanged application tree.

## Final QA Validation and Release Readiness Assessment — 2026-12-26

**Application baseline evaluated:** `5b47099bf48be57b872f841ab6020a4f4d389748` (main), clean before and after the reported runs. **Date:** 2026-12-26. **Scope:** local portfolio QA. **Approval status:** Marian Nistor explicitly approved the Local QA reconciliation, technical adaptations, historical carry-forward and documented limitations on 2026-12-26. Documentation-only PR review and integration remain pending.

| Defect | Severity | Integrated merge | Verified ancestry | Disposition |
| --- | --- | --- | --- | --- |
| BUG-PIZZA-001 | Medium | 5966a3d | PASS | Closed within recorded corrective scope |
| BUG-PIZZA-002 | High | e623f53 | PASS | Closed within recorded corrective scope |
| BUG-PIZZA-003 | High | 6d0b094 | PASS | Closed within recorded corrective scope |

Three of three reported corrective integrations are in the evaluated main baseline. No new confirmed application defect was reported across the Final QA runs. The historical original defect statuses and reproduction evidence remain unchanged. The TC-DISC-005 linkage is contextual: explicit removal confirmation remains historical; the repeated QA10 test passed with exact 100/10/90 RON values in QA-FINAL-05A. QA-FINAL-04C and 05A support corrective scope for authorization and recovery.

Four documentation observations remain distinct from application defects: stale revision notices, historical/current baseline distinction, unreconciled 100 cumulative executions, and evidence file inventory/semantic-review limitations. This revision addresses the first two; 19/19 linked files were inventoried, not independently visually reviewed. The 380 cumulative figure remains unverified.

**Final release decision (owner-approved, 2026-12-26): GO for controlled Local QA & Portfolio Demonstration** using fictional data and non-live services. The owner explicitly accepted the technical adaptations, 112 historical Pass results carried forward, and documented residual risks. **NO-GO for unrestricted production release.** This is a scope-limited decision, not production deployment approval or evidence of complete acceptance coverage.
