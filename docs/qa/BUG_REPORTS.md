# Defect Reports

## 1. Document Information

| Field                     | Details                                           |
| ------------------------- | ------------------------------------------------- |
| Project                   | Pizzashop                                         |
| Document ID               | DR-PIZZA-001                                      |
| Version                   | 1.2                                               |
| Author                    | Marian Nistor                                     |
| Role                      | Software Tester / QA Engineer (Portfolio Project) |
| Created                   | 2026-12-19                                        |
| Last Updated              | 2026-12-21                                        |
| Status                    | Defect Resolution Partially Completed             |
| Test Cycle                | Cycle 01 + Post-Cycle Retesting                   |
| Application Baseline      | 1e1faeb                                           |
| Correction Branch         | fix/BUG-PIZZA-003                                 |
| Related Test Plan         | [TEST_PLAN.md](TEST_PLAN.md)                      |
| Related Test Cases        | [TEST_CASES.md](TEST_CASES.md)                    |
| Test Execution            | [TEST_EXECUTION.md](TEST_EXECUTION.md)            |
| Test Summary Report       | [TEST_SUMMARY_REPORT.md](TEST_SUMMARY_REPORT.md)  |
| Reporting Completion Date | 2026-12-19                                        |

### Revision History

| Version | Date       | Author        | Description                                                                                              |
| ------- | ---------- | ------------- | -------------------------------------------------------------------------------------------------------- |
| 1.0     | 2026-12-19 | Marian Nistor | Initial Cycle 01 defect reporting.                                                                       |
| 1.1     | 2026-12-21 | Marian Nistor | Documented BUG-PIZZA-003 resolution, retest results, supporting evidence, and updated defect statistics. |
| 1.2     | 2026-12-21 | Marian Nistor | Recorded BUG-PIZZA-003 integration into main and successful post-integration automated verification.     |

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

| Status      | Description                                 |
| ----------- | ------------------------------------------- |
| New         | Defect reported                             |
| Open        | Defect accepted for investigation           |
| In Progress | Resolution work has started                 |
| Fixed       | A correction has been implemented           |
| Retest      | Correction is ready for verification        |
| Reopened    | Defect remains reproducible after retesting |
| Closed      | Correction verified successfully            |
| Deferred    | Resolution postponed                        |
| Rejected    | Report not accepted as a valid defect       |
| Duplicate   | Defect already reported                     |

## 7. Defect Summary

| Metric                 | Count |
| ---------------------- | ----: |
| Total Reported Defects |     3 |
| Critical Severity      |     0 |
| High Severity          |     2 |
| Medium Severity        |     1 |
| Low Severity           |     0 |
| Unresolved Defects     |     2 |
| Closed Defects         |     1 |

### Defect Priority Distribution

| Priority | Count |
| -------- | ----: |
| P1       |     1 |
| P2       |     1 |
| P3       |     1 |
| P4       |     0 |
| Total    |     3 |

### Defect Lifecycle Summary

| Status      | Count |
| ----------- | ----: |
| New         |     2 |
| Open        |     0 |
| In Progress |     0 |
| Fixed       |     0 |
| Retest      |     0 |
| Reopened    |     0 |
| Closed      |     1 |
| Deferred    |     0 |
| Rejected    |     0 |
| Duplicate   |     0 |

All three reported defects remained unresolved at the end of Cycle 01 on 2026-12-19.

Following corrective action and successful retesting on 2026-12-21, BUG-PIZZA-003 was closed. Two defects remain unresolved.

## 8. Defect Register

| Defect ID     | Title                                                          | Test Case   | Severity | Priority | Status |
| ------------- | -------------------------------------------------------------- | ----------- | -------- | -------- | ------ |
| BUG-PIZZA-001 | Applied discount code cannot be removed from the shopping cart | TC-DISC-005 | Medium   | P3       | New    |
| BUG-PIZZA-002 | Password recovery page fails to load                           | TC-PWD-001  | High     | P2       | New    |
| BUG-PIZZA-003 | Unauthorized access to customer order details                  | TC-ORD-005  | High     | P1       | Closed |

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

Following corrective action and successful retesting on 2026-12-21, the current defect resolution status is:

| Defect ID     | Severity | Priority | Status |
| ------------- | -------- | -------- | ------ |
| BUG-PIZZA-001 | Medium   | P3       | New    |
| BUG-PIZZA-002 | High     | P2       | New    |
| BUG-PIZZA-003 | High     | P1       | Closed |

BUG-PIZZA-003 was resolved through server-side order authorization controls and verified through confirmation testing and targeted regression testing in the isolated QA environment.

The verification activities included:

- 11 automated tests passed.
- 9 manual tests passed.
- Successful Stripe Sandbox payment verification.
- Successful payment status persistence verification in the QA database.

BUG-PIZZA-002 requires high-priority corrective action to restore password recovery functionality.

BUG-PIZZA-001 requires clarification of the intended discount code removal and replacement behavior.

**Defect Reporting Status:** Completed — Cycle 01.

**Defect Resolution Status:** Partially Completed — 1 of 3 defects closed.

**Defect Closure Rate:** 33.33%.

**Release Integration Status:** BUG-PIZZA-003 correction integrated into main through Pull Request #1 on 2026-12-21. Post-integration automated regression and Django system checks passed.

**Release Recommendation:** NO-GO for unrestricted production release.

Confirmation testing and targeted regression testing must be performed for the remaining defects after corrective changes are implemented.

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
| Status          | New                                                          |
| Reported By     | Marian Nistor                                                |
| Date Reported   | 2026-12-19                                                   |
| Environment     | Local QA — Django 6.0.7, Python 3.14.5, Google Chrome        |
| Reproducibility | Observed; repeat verification pending                        |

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

Evidence file storage pending confirmation.

### Proposed Resolution

Restore or implement the required password recovery templates, verify the URL configuration, and perform confirmation and regression testing.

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
