# Test Execution Report

## 1. Document Information

| Field                     | Details                                           |
| ------------------------- | ------------------------------------------------- |
| Project                   | Pizzashop                                         |
| Document ID               | TE-PIZZA-001                                      |
| Version                   | 1.0                                               |
| Author                    | Marian Nistor                                     |
| Role                      | Software Tester / QA Engineer (Portfolio Project) |
| Created                   | 2026-12-19                                        |
| Status                    | Completed — Release Not Recommended               |
| Test Cycle                | Cycle 01                                          |
| Application Baseline      | 1e1faeb                                           |
| Related Test Plan         | [TEST_PLAN.md](TEST_PLAN.md)                      |
| Related Test Cases        | [TEST_CASES.md](TEST_CASES.md)                    |
| Related RTM               | [RTM.md](RTM.md)                                  |
| Defect Reports            | [BUG_REPORTS.md](BUG_REPORTS.md)                  |
| Test Summary Report       | [TEST_SUMMARY_REPORT.md](TEST_SUMMARY_REPORT.md)  |
| Execution Completion Date | 2026-12-19                                        |

## 2. Purpose

This document records the formal execution of manual test cases designed for the Pizzashop application.

Its objectives are to:

- Record actual test results.
- Compare expected and actual application behavior.
- Track test execution progress.
- Collect reproducible test evidence.
- Identify and document software defects.
- Support regression testing and release readiness assessment.

## 3. Test Environment

| Component                      | Configuration                                    |
| ------------------------------ | ------------------------------------------------ |
| Operating System               | Windows                                          |
| Python                         | 3.14.5                                           |
| Django                         | 6.0.7                                            |
| Database Engine                | SQLite                                           |
| Test Database                  | db_qa.sqlite3 — Isolated QA Database             |
| QA Settings                    | pizzashop.settings_qa                            |
| Primary Browser                | Google Chrome                                    |
| Secondary Browser              | Microsoft Edge — Planned, Not Verified           |
| IDE                            | Visual Studio Code / PyCharm                     |
| Application URL                | <http://127.0.0.1:8001/>                         |
| Administration URL             | <http://127.0.0.1:8001/admin/>                   |
| Payment Environment            | Stripe Test Mode                                 |
| Email Environment              | File-based and in-memory email backends          |
| Social Authentication          | Authorized Google and Facebook QA configurations |
| Responsive Testing             | Chrome Developer Tools                           |
| Background Reminder Scheduler  | Disabled during standard QA execution            |
| Source Control                 | Git and GitHub                                   |
| Application Reference Baseline | 1e1faeb                                          |
| Test Execution Type            | Manual and Technical Verification                |

The application reference baseline was supplemented by local QA configuration, isolated test data and a scheduler configuration guard.

Abandoned cart reminder functionality was verified through controlled manual execution.

## 4. Environment Readiness Checklist

| Check ID | Verification                                 | Result |
| -------- | -------------------------------------------- | ------ |
| ENV-001  | Git working tree clean before QA preparation | Pass   |
| ENV-002  | Local and remote branches synchronized       | Pass   |
| ENV-003  | Python version verified                      | Pass   |
| ENV-004  | Django version verified                      | Pass   |
| ENV-005  | Dependency integrity verified                | Pass   |
| ENV-006  | Django system checks completed               | Pass   |
| ENV-007  | Model and migration consistency verified     | Pass   |
| ENV-008  | No pending database migrations               | Pass   |
| ENV-009  | Database backup created                      | Pass   |
| ENV-010  | Backup file hash comparison                  | Pass   |
| ENV-011  | Isolated test database prepared              | Pass   |
| ENV-012  | Application server available                 | Pass   |
| ENV-013  | Test data prepared                           | Pass   |
| ENV-014  | Primary browser environment verified         | Pass   |
| ENV-015  | External integration safety verified         | Pass   |

**Environment Readiness Result:** 15/15 checks passed.

The isolated QA environment was prepared and verified for the planned local testing activities.

External integrations were restricted to authorized QA configurations and test-mode transactions.

### Database Backup

| Field            | Details                                        |
| ---------------- | ---------------------------------------------- |
| Backup Date      | 2026-12-19                                     |
| Database Engine  | SQLite                                         |
| Backup File      | pizzashop-db-before-qa-20261219-111732.sqlite3 |
| File Size        | 458752 bytes                                   |
| Hash Comparison  | True                                           |
| Storage Location | Outside the Git repository                     |
| Restoration Test | Not Performed                                  |

Environment readiness checks are recorded separately from formal functional test execution metrics.

## 5. Test Execution Status Definitions

| Status         | Definition                                                                   |
| -------------- | ---------------------------------------------------------------------------- |
| Not Run        | The test case has not been executed                                          |
| Pass           | Actual results match expected results                                        |
| Fail           | Actual results differ from expected results                                  |
| Blocked        | Execution cannot proceed because of a dependency or environmental limitation |
| Not Applicable | The test case does not apply to the confirmed testing scope                  |

## 6. Final Execution Summary

| Metric                             |   Value |
| ---------------------------------- | ------: |
| Planned Test Cases                 |     120 |
| Recorded Test Results              |     120 |
| Unique Test Results                |     120 |
| Executed Test Cases                |     114 |
| Passed                             |     112 |
| Failed                             |       2 |
| Blocked                            |       6 |
| Not Run                            |       0 |
| Not Applicable                     |       0 |
| Missing Test Cases                 |       0 |
| Unexpected Test Cases              |       0 |
| Duplicate Results                  |       0 |
| Test Case Status Coverage          | 100.00% |
| Execution Rate                     |  95.00% |
| Pass Rate                          |  98.25% |
| Failure Rate Among Executed Tests  |   1.75% |
| Blocked Test Rate                  |   5.00% |
| Passed Tests Against Total Planned |  93.33% |
| Requirements Design Coverage       | 100.00% |
| Reported Defects                   |       3 |

**Metric Calculation Rules:**

- Execution Rate = (Passed + Failed) / (Planned - Not Applicable) × 100.
- Pass Rate = Passed / (Passed + Failed) × 100.
- Test Case Status Coverage = Recorded Unique Results / Planned Test Cases × 100.
- Requirements Design Coverage = Requirements Mapped to Test Cases / Total Requirements × 100.

Blocked test cases are excluded from the executed test pass rate.

Smoke testing and environment readiness checks are reported separately.

### Priority-Based Execution Summary

| Priority  | Planned |    Pass |  Fail | Blocked | Not Run |   N/A |
| --------- | ------: | ------: | ----: | ------: | ------: | ----: |
| Critical  |      28 |      27 |     1 |       0 |       0 |     0 |
| High      |      69 |      62 |     1 |       6 |       0 |     0 |
| Medium    |      23 |      23 |     0 |       0 |       0 |     0 |
| Low       |       0 |       0 |     0 |       0 |       0 |     0 |
| **Total** | **120** | **112** | **2** |   **6** |   **0** | **0** |

### Priority-Based Quality Metrics

| Priority    | Execution Rate |  Pass Rate |
| ----------- | -------------: | ---------: |
| Critical    |        100.00% |     96.43% |
| High        |         91.30% |     98.41% |
| Medium      |        100.00% |    100.00% |
| Low         |            N/A |        N/A |
| **Overall** |     **95.00%** | **98.25%** |

Critical and High priority test cases represent 80.83% of the planned test scope.

All Critical priority test cases were executed, with one failure recorded.

Six High priority test cases remained blocked.

The priority-based results were validated by matching test case priorities from TEST_CASES.md against the recorded execution results.

All 120 test cases were successfully mapped, with no missing priorities.

Test case priority and defect severity are separate classifications.

## 7. Test Execution Rules

- Execute test cases according to documented preconditions and steps.
- Record actual results objectively.
- Assign a status based on observed behavior.
- Record execution dates and relevant environmental details.
- Capture evidence when necessary.
- Link failed test cases to corresponding defect reports.
- Use fictional customer information and controlled test accounts.
- Never perform live financial transactions.
- Never publish credentials, tokens, personal information, or sensitive database contents.
- Record environmental limitations without incorrectly classifying blocked tests as failures.
- Preserve previous execution results when performing retesting.

## 8. Test Evidence Convention

Evidence files should be stored in the `evidence/` directory.

Recommended naming convention:

`TEST-CASE-ID_DESCRIPTION_YYYYMMDD.png`

Examples:

- `TC-HOME-001_homepage_20261219.png`
- `TC-CART-001_product-added_20261219.png`
- `TC-CHK-004_invalid-email_20261219.png`

Evidence must be reviewed for sensitive information before publication.

## 9. Test Execution Results

Formal test execution for Cycle 01 has been completed.

All 120 planned test cases have a recorded execution status across 22 test suites.

The final execution record reconciliation confirmed:

- 120 planned test cases.
- 120 recorded test results.
- 120 unique test case identifiers.
- No missing test cases.
- No unexpected test cases.
- No duplicate execution records.

The individual test execution records are documented in the test suite sections below.

Failed and blocked test cases are linked to the corresponding defect reports in [BUG_REPORTS.md](BUG_REPORTS.md).

The consolidated quality assessment is available in [TEST_SUMMARY_REPORT.md](TEST_SUMMARY_REPORT.md).

## 10. Known Limitations

- Formal execution results are not inferred from previous informal checks.
- Requirements design coverage does not represent a test pass rate.
- Testing was performed primarily in an isolated local QA environment.
- Stripe integration testing was restricted to test-mode transactions.
- Social authentication testing was restricted to authorized QA configurations.
- Email notification testing primarily used local capture and in-memory backends.
- Responsive testing used browser emulation rather than physical mobile devices.
- Cross-browser compatibility was not comprehensively verified.
- Security testing was limited to selected authorized local scenarios.
- Background scheduler timing and concurrency were not comprehensively verified.
- Load testing and production deployment validation were outside the formal scope.
- Database backup integrity was verified by hash comparison, but restoration was not tested.
- Test design, execution, and review were performed by the same portfolio project author.

## 11. Execution Cycle Conclusion

Formal test execution for Cycle 01 has been completed.

| Exit Criterion                      | Target       | Actual | Result  |
| ----------------------------------- | ------------ | ------ | ------- |
| Execution Rate                      | At least 95% | 95.00% | Met     |
| Pass Rate                           | At least 95% | 98.25% | Met     |
| Requirements Design Coverage        | 100%         | 100%   | Met     |
| Unresolved Critical or High Defects | 0            | 2 High | Not Met |

A total of 120 planned test cases received a recorded status:

- Passed: 112.
- Failed: 2.
- Blocked: 6.
- Not Run: 0.

Three defects were documented during the formal test cycle.

The quantitative execution and pass rate targets were achieved. However, two unresolved high-severity defects prevent unconditional release approval.

**Execution Cycle Status:** Completed.

**Application Release Recommendation:** NO-GO for unrestricted production release.

Corrective development, confirmation testing and targeted regression testing are required before reconsidering release readiness.

For the consolidated assessment, refer to [TEST_SUMMARY_REPORT.md](TEST_SUMMARY_REPORT.md).

### Test Suite 01 — Homepage

Execution date: 2026-12-19

Executed by: Marian Nistor

Environment: Isolated QA Environment

| Test Case ID | Actual Result                                       | Status |
| ------------ | --------------------------------------------------- | ------ |
| TC-HOME-001  | Homepage loaded successfully.                       | Pass   |
| TC-HOME-002  | Navigation to the product catalog worked correctly. | Pass   |
| TC-HOME-003  | Homepage images were displayed correctly.           | Pass   |
| TC-HOME-004  | Featured product navigation worked correctly.       | Pass   |
| TC-HOME-005  | No horizontal overflow was observed during testing. | Pass   |
| TC-HOME-006  | Navigation back to the homepage worked correctly.   | Pass   |

**Suite summary:** 6 executed, 6 passed, 0 failed, 0 blocked.

**Pass rate:** 100%.

**Defects reported:** None.

### Test Suite 02 — Product Catalog

Execution date: 2026-12-19

Executed by: Marian Nistor

Environment: Isolated QA Environment

| Test Case ID | Actual Result                                             | Status |
| ------------ | --------------------------------------------------------- | ------ |
| TC-CAT-001   | Product catalog loaded successfully.                      | Pass   |
| TC-CAT-002   | Product category navigation worked correctly.             | Pass   |
| TC-CAT-003   | Product card information matched the expected data.       | Pass   |
| TC-CAT-004   | Navigation to product details worked correctly.           | Pass   |
| TC-CAT-005   | Product images and descriptions met the expected results. | Pass   |
| TC-CAT-006   | Nonexistent category was handled as expected.             | Pass   |

**Suite summary:** 6 executed, 6 passed, 0 failed, 0 blocked.

**Pass rate:** 100%.

**Defects reported:** None.

### Test Suite 03 — Product Details and Customization

Execution date: 2026-12-19

Executed by: Marian Nistor

Environment: Isolated QA Environment

| Test Case ID | Actual Result                                                           | Status |
| ------------ | ----------------------------------------------------------------------- | ------ |
| TC-PROD-001  | Product details were displayed as expected.                             | Pass   |
| TC-PROD-002  | Pizza size selection and corresponding prices met the expected results. | Pass   |
| TC-PROD-003  | Topping selection and price calculation worked correctly.               | Pass   |
| TC-PROD-004  | Beverage selection and price calculation worked correctly.              | Pass   |
| TC-PROD-005  | Combined product customization met the expected results.                | Pass   |
| TC-PROD-006  | Minimum product quantity validation met the expected results.           | Pass   |
| TC-PROD-007  | Invalid product quantity handling met the expected results.             | Pass   |

**Suite summary:** 7 executed, 7 passed, 0 failed, 0 blocked.

**Pass rate:** 100%.

**Defects reported:** None.

### Test Suite 04 — Shopping Cart

Execution date: 2026-12-19

Executed by: Marian Nistor

Environment: Isolated QA Environment

| Test Case ID | Actual Result                                                 | Status |
| ------------ | ------------------------------------------------------------- | ------ |
| TC-CART-001  | Product was successfully added to the shopping cart.          | Pass   |
| TC-CART-002  | Increasing product quantity updated the cart total correctly. | Pass   |
| TC-CART-003  | Decreasing product quantity updated the cart total correctly. | Pass   |
| TC-CART-004  | Product was successfully removed from the shopping cart.      | Pass   |
| TC-CART-005  | Cart total with multiple products met the expected results.   | Pass   |
| TC-CART-006  | Empty cart behavior met the expected results.                 | Pass   |
| TC-CART-007  | Cart contents and customization persisted after page refresh. | Pass   |

**Suite summary:** 7 executed, 7 passed, 0 failed, 0 blocked.

**Pass rate:** 100%.

**Defects reported:** None.

### Test Suite 05 — Discount Codes

Execution date: 2026-12-19

Executed by: Marian Nistor

Environment: Isolated QA Environment

| Test Case ID | Actual Result                                                                                                                       | Status  |
| ------------ | ----------------------------------------------------------------------------------------------------------------------------------- | ------- |
| TC-DISC-001  | Valid discount code was applied successfully.                                                                                       | Pass    |
| TC-DISC-002  | Invalid discount code was rejected as expected.                                                                                     | Pass    |
| TC-DISC-003  | Expired discount code was rejected as expected.                                                                                     | Pass    |
| TC-DISC-004  | Empty discount code submission met the expected validation results.                                                                 | Pass    |
| TC-DISC-005  | Repeated discount application could not be completed because the discount form was hidden after the initial successful application. | Blocked |

**Suite summary:** 5 planned, 4 executed, 4 passed, 0 failed, 1 blocked.

**Execution rate:** 80%.

**Pass rate:** 100%.

**Related issue:** BUG-PIZZA-001.

**Exploratory investigation:** EXP-DISC-001.

The technical investigation confirmed that the discount application form is hidden while a valid discount is active. The blocked test requires further validation following requirement clarification or implementation changes.

### Test Suite 06 — Checkout

Execution date: 2026-12-19

Executed by: Marian Nistor

Environment: Isolated QA Environment

| Test Case ID | Actual Result                                                                      | Status |
| ------------ | ---------------------------------------------------------------------------------- | ------ |
| TC-CHK-001   | Checkout page loaded successfully.                                                 | Pass   |
| TC-CHK-002   | Valid customer information could be entered successfully.                          | Pass   |
| TC-CHK-003   | Mandatory field validation met the expected results.                               | Pass   |
| TC-CHK-004   | Invalid email addresses were rejected as expected.                                 | Pass   |
| TC-CHK-005   | Checkout total was consistent with the shopping cart total and applicable charges. | Pass   |
| TC-CHK-006   | Checkout form visual consistency met the expected results.                         | Pass   |

**Suite summary:** 6 executed, 6 passed, 0 failed, 0 blocked.

**Pass rate:** 100%.

**Defects reported:** None.

### Test Suite 07 — Cash on Delivery

Execution date: 2026-12-19

Executed by: Marian Nistor

Environment: Isolated QA Environment

| Test Case ID | Actual Result                                                                                 | Status |
| ------------ | --------------------------------------------------------------------------------------------- | ------ |
| TC-COD-001   | Cash on delivery payment method was selected successfully.                                    | Pass   |
| TC-COD-002   | Cash on delivery order was created successfully and verified in the administration dashboard. | Pass   |
| TC-COD-003   | Duplicate order prevention met the expected results during the defined test scenarios.        | Pass   |
| TC-COD-004   | Shopping cart was cleared successfully after order completion.                                | Pass   |

**Suite summary:** 4 executed, 4 passed, 0 failed, 0 blocked.

**Execution rate:** 100%.

**Pass rate:** 100%.

**Defects reported:** None.

**Environment verification:** Dedicated QA database and file-based email backend confirmed before execution.

### Test Suite 08 — Stripe Payment Integration

Execution date: 2026-12-19

Executed by: Marian Nistor

Environment: Isolated QA Environment — Stripe Test Mode

| Test Case ID | Actual Result                                                                                                      | Status |
| ------------ | ------------------------------------------------------------------------------------------------------------------ | ------ |
| TC-PAY-001   | Online payment selection successfully redirected the customer to Stripe Checkout in test mode.                     | Pass   |
| TC-PAY-002   | Successful test payment was processed and the order was marked as paid.                                            | Pass   |
| TC-PAY-003   | Declined test payment was handled correctly and the order remained unpaid.                                         | Pass   |
| TC-PAY-004   | Payment cancellation was handled correctly and the order remained unpaid.                                          | Pass   |
| TC-PAY-005   | Payment amount and currency were consistent with the expected order total.                                         | Pass   |
| TC-PAY-006   | No duplicate successful payment was identified during the defined confirmation-page refresh and revisit scenarios. | Pass   |

**Suite summary:** 6 executed, 6 passed, 0 failed, 0 blocked.

**Execution rate:** 100%.

**Pass rate:** 100%.

**Defects reported:** None during the defined test scenarios.

**Environment verification:** Dedicated QA database, Stripe test-mode credentials, file-based email backend and disabled abandoned cart scheduler confirmed before execution.

**Limitations:** Live payments, concurrent payment requests, webhook reliability and comprehensive payment idempotency were not validated. Potential risks identified during source code review require separate investigation.

### Test Suite 09 — User Registration

Execution date: 2026-12-19

Executed by: Marian Nistor

Environment: Isolated QA Environment

| Test Case ID | Actual Result                                                             | Status |
| ------------ | ------------------------------------------------------------------------- | ------ |
| TC-REG-001   | A new user account was successfully registered using valid information.   | Pass   |
| TC-REG-002   | Registration with an existing username was rejected as expected.          | Pass   |
| TC-REG-003   | Invalid email addresses were rejected as expected.                        | Pass   |
| TC-REG-004   | Mismatched passwords triggered the expected validation response.          | Pass   |
| TC-REG-005   | Weak passwords were rejected according to the configured password policy. | Pass   |
| TC-REG-006   | Required field validation met the expected results.                       | Pass   |

**Suite summary:** 6 executed, 6 passed, 0 failed, 0 blocked.

**Execution rate:** 100%.

**Pass rate:** 100%.

**Defects reported:** None.

### Test Suite 10 — Traditional Login and Logout

Execution date: 2026-12-19

Executed by: Marian Nistor

Environment: Isolated QA Environment

| Test Case ID | Actual Result                                                          | Status |
| ------------ | ---------------------------------------------------------------------- | ------ |
| TC-AUTH-001  | User successfully authenticated using valid credentials.               | Pass   |
| TC-AUTH-002  | Authentication with an incorrect password was rejected.                | Pass   |
| TC-AUTH-003  | Authentication with a nonexistent username was rejected.               | Pass   |
| TC-AUTH-004  | Empty credential submissions met the expected validation results.      | Pass   |
| TC-AUTH-005  | User successfully logged out and returned to an unauthenticated state. | Pass   |
| TC-AUTH-006  | Direct access to the tested protected page after logout was prevented. | Pass   |

**Suite summary:** 6 executed, 6 passed, 0 failed, 0 blocked.

**Execution rate:** 100%.

**Pass rate:** 100%.

**Defects reported:** None.

**Limitation:** These results apply to the defined authentication scenarios and do not constitute a comprehensive authentication security assessment.

### Test Suite 11 — Google Authentication

**Execution Date:** 2026-12-19  
**Environment:** Local QA Environment  
**Browser:** Google Chrome  
**Requirement:** REQ-011  
**Tester:** Marian Nistor

| Test Case ID | Actual Result                                                                                                                      | Status |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------- | ------ |
| TC-GOOG-001  | Google authentication was initiated successfully and redirected the user to the Google authentication interface.                   | Pass   |
| TC-GOOG-002  | Authentication was completed successfully using an authorized Google account in the QA environment.                                | Pass   |
| TC-GOOG-003  | Authentication cancellation was handled correctly, and the user remained unauthenticated.                                          | Pass   |
| TC-GOOG-004  | Repeated authentication correctly associated the Google account with the existing application account without creating duplicates. | Pass   |

### Execution Summary

- Total test cases: 4
- Passed: 4
- Failed: 0
- Blocked: 0
- Pass rate: 100%

### Environment Configuration Validation\*\*

- Dedicated Google OAuth Client ID and Client Secret verified.
- QA callback configured for port 8001.
- QA database isolation confirmed.
- OAuth credentials excluded from version control.
- Django system check completed without issues.

**Conclusion:** All Google Authentication test cases passed. No defects were identified within the executed test scope.

### Test Suite 12 — Facebook Authentication

**Execution Date:** 2026-12-19  
**Environment:** Isolated QA HTTPS environment  
**Browser:** Google Chrome  
**Requirement:** REQ-012

| Test Case ID | Actual Result                                                                                                                      | Status |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------- | ------ |
| TC-FB-001    | Facebook OAuth authorization page opened successfully through HTTPS.                                                               | Pass   |
| TC-FB-002    | Facebook authentication completed successfully using an authorized account.                                                        | Pass   |
| TC-FB-003    | Authentication was cancelled and the application displayed the Login Cancelled page without establishing an authenticated session. | Pass   |
| TC-FB-004    | Repeated authentication succeeded. The Facebook account association count remained unchanged at 1.                                 | Pass   |

## Suite Summary

- Total test cases: 4
- Passed: 4
- Failed: 0
- Blocked: 0
- Pass rate: 100%

## Environment Notes

- Dedicated Facebook QA test application.
- Isolated OAuth credentials and QA database.
- HTTPS connectivity established through ngrok with HTTP Basic authentication.
- Initial HTTP connectivity blocker resolved.

## Observations and Limitations

- The default authentication cancellation page does not follow the application's visual design.
- Media files are not served in the temporary HTTPS environment.
- Public Facebook authentication and Meta App Review remain outside the scope of this execution.
- Authentication was tested using an authorized account only.

### Test Suite 13 — Password Recovery

**Execution Date:** 2026-12-19

**Environment:** Local QA

**Requirement:** REQ-013

**Test Techniques:** Functional Testing, Negative Testing, Integration Testing, Error Guessing

| Test Case ID | Actual Result                                                                                            | Status  | Defect ID     |
| ------------ | -------------------------------------------------------------------------------------------------------- | ------- | ------------- |
| TC-PWD-001   | Password recovery page failed to load due to a missing Django template, resulting in HTTP 500.           | Fail    | BUG-PIZZA-002 |
| TC-PWD-002   | Unknown email address handling could not be verified because the password recovery page was unavailable. | Blocked | BUG-PIZZA-002 |
| TC-PWD-003   | Successful password reset could not be verified because the recovery workflow was unavailable.           | Blocked | BUG-PIZZA-002 |
| TC-PWD-004   | Invalid reset token handling could not be verified through the planned recovery workflow.                | Blocked | BUG-PIZZA-002 |
| TC-PWD-005   | Reset token reuse prevention could not be verified through the planned recovery workflow.                | Blocked | BUG-PIZZA-002 |
| TC-PWD-006   | Password confirmation validation could not be verified because the recovery workflow was unavailable.    | Blocked | BUG-PIZZA-002 |

#### Suite Summary — Password Recovery

- Total Test Cases: 6
- Passed: 0
- Failed: 1
- Blocked: 5
- Pass Rate: 0%
- New Defects: 1

#### Technical Validation — Password Recovery

- Password recovery URL identified in accounts/urls.py.
- Django PasswordResetView configuration reviewed.
- TemplateDoesNotExist exception observed when accessing the password recovery page.
- Required password recovery templates were absent from the accounts template directory.
- Defect documented as BUG-PIZZA-002.

**Observations:** The missing templates prevented execution of the planned password recovery workflow.

**Limitations:** Email delivery, reset token validation, password replacement and token reuse prevention were not verified through the blocked workflow.

**Conclusion:** Password Recovery did not meet the expected functional requirements. Corrective development and subsequent confirmation and regression testing are required.

### Test Suite 14 — Favorites Management

**Requirement:** REQ-014  
**Execution Date:** 2026-12-19  
**Environment:** Local QA  
**Executed By:** Marian Nistor

| Test Case ID | Actual Result                                                      | Status | Defect ID |
| ------------ | ------------------------------------------------------------------ | ------ | --------- |
| TC-FAV-001   | Product successfully added to favorites.                           | Pass   | —         |
| TC-FAV-002   | Favorite products displayed correctly without duplicates.          | Pass   | —         |
| TC-FAV-003   | Selected product successfully removed from favorites.              | Pass   | —         |
| TC-FAV-004   | Favorites persisted after logout and subsequent login.             | Pass   | —         |
| TC-FAV-005   | Unauthenticated access to private favorites was restricted.        | Pass   | —         |
| TC-FAV-006   | Favorites were correctly isolated between different user accounts. | Pass   | —         |

#### Suite Summary — Favorites Management

- Total Test Cases: 6
- Passed: 6
- Failed: 0
- Blocked: 0
- Pass Rate: 100%
- New Defects: 0

**Conclusion:** All planned Favorites Management test cases passed. No defects were reported within the tested scenarios.

### Test Suite 15 — Order Tracking

**Execution Date:** 2026-12-19

**Environment:** Local QA

**Requirement:** REQ-015

**Test Techniques:** Functional Testing, Negative Testing, Integration Testing, Security Testing

| Test Case ID | Actual Result                                                                                                 | Status | Defect ID     |
| ------------ | ------------------------------------------------------------------------------------------------------------- | ------ | ------------- |
| TC-ORD-001   | Order confirmation and tracking reference were displayed successfully.                                        | Pass   | —             |
| TC-ORD-002   | Order details displayed the expected products, quantities, prices and customer information.                   | Pass   | —             |
| TC-ORD-003   | Current order status was displayed correctly.                                                                 | Pass   | —             |
| TC-ORD-004   | Access to a nonexistent order reference returned HTTP 404.                                                    | Pass   | —             |
| TC-ORD-005   | Unauthorized users and unauthenticated visitors could access customer order details using a direct order URL. | Fail   | BUG-PIZZA-003 |

#### Suite Summary — Order Tracking

- Total Test Cases: 5
- Passed: 4
- Failed: 1
- Blocked: 0
- Pass Rate: 80%
- New Defects: 1

#### Technical Validation — Order Tracking

- Order confirmation and tracking reference verified.
- Order information and current status reviewed.
- Nonexistent order reference returned HTTP 404.
- Direct access to an existing order tested using a different user account.
- Direct access reproduced in an unauthenticated browser session.
- Unauthorized disclosure of customer order information confirmed.
- Defect documented as BUG-PIZZA-003.
- Severity: High.
- Priority: P1.
- Security classification: CWE-639.

**Observations:** Customer order details were accessible through a predictable order reference without sufficient authorization checks.

**Limitations:** Testing was restricted to selected order references and local QA accounts. A comprehensive access control security assessment was not performed.

**Conclusion:** Four functional scenarios passed. The unauthorized order access scenario failed. Corrective development, confirmation testing and regression testing are required before an unrestricted production release.

### Test Suite 16 — Order Status Management

**Execution Date:** 2026-12-19

**Environment:** Local QA

**Requirement:** REQ-016

| Test Case ID | Actual Result                                                                            | Status | Defect ID |
| ------------ | ---------------------------------------------------------------------------------------- | ------ | --------- |
| TC-STS-001   | Initial order status correctly displayed as In Preparation.                              | Pass   | —         |
| TC-STS-002   | Order status successfully updated to On the Way.                                         | Pass   | —         |
| TC-STS-003   | Order status successfully updated to Delivered.                                          | Pass   | —         |
| TC-STS-004   | Delivered status persisted after restarting the Django server.                           | Pass   | —         |
| TC-STS-005   | Non-admin access to the administration dashboard and order modification page was denied. | Pass   | —         |

#### Suite Summary — Order Status Management

- Total Test Cases: 5
- Passed: 5
- Failed: 0
- Blocked: 0
- Pass Rate: 100%
- New Defects: 0

**Conclusion:** All planned Order Status Management test
cases passed within the tested scenarios.

**Limitation:** Authorization testing was limited to
access through the administration interface.

### Test Suite 17 — Email Notifications

**Execution Date:** 2026-12-19

**Environment:** Local QA

**Requirement:** REQ-017

**Test Techniques:** Functional Testing, Integration Testing, Fault Injection, Mocking

| Test Case ID | Actual Result                                                                  | Status | Defect ID |
| ------------ | ------------------------------------------------------------------------------ | ------ | --------- |
| TC-EMAIL-001 | Email notifications generated successfully after order status changes.         | Pass   | —         |
| TC-EMAIL-002 | Email recipient matched the email address stored in the order.                 | Pass   | —         |
| TC-EMAIL-003 | Email subject, order reference and status information were correct.            | Pass   | —         |
| TC-EMAIL-004 | Simulated SMTP failure was handled without preventing the order status update. | Pass   | —         |
| TC-EMAIL-005 | Repeated saves without status changes generated zero email send attempts.      | Pass   | —         |

#### Suite Summary — Email Notifications

- Total Test Cases: 5
- Passed: 5
- Failed: 0
- Blocked: 0
- Pass Rate: 100%
- New Defects: 0

## Technical Validation

- Email backend: Django file-based backend.
- SMTP failure simulation: unittest.mock and SMTPException.
- Notification failure result: False.
- Order status saved during simulated failure: True.
- Duplicate notification attempts: 0.
- Test transactions rolled back to preserve existing QA data.

**Observations:** Email failure handling follows a best-effort strategy. Explicit exception logging could improve operational monitoring.

**Limitations:** Live SMTP delivery, concurrent notification processing and retry mechanisms were not validated.

**Conclusion:** All planned Email Notifications test cases passed within the tested scenarios.

### Test Suite 18 — Abandoned Cart Reminders

**Execution Date:** 2026-12-19

**Environment:** Local QA

**Requirement:** REQ-018

**Test Techniques:** Boundary Value Analysis, Functional Testing, Integration Testing, Negative Testing, Mocking

| Test Case ID | Actual Result                                                                                                           | Status | Defect ID |
| ------------ | ----------------------------------------------------------------------------------------------------------------------- | ------ | --------- |
| TC-ACR-001   | Inactivity threshold correctly evaluated at 59, 60 and 61 minutes.                                                      | Pass   | —         |
| TC-ACR-002   | Reminder email generated with the correct recipient, subject, product, quantity and reminder timestamp.                 | Pass   | —         |
| TC-ACR-003   | Repeated checkout verification confirmed snapshot deletion and zero abandoned cart reminders after successful purchase. | Pass   | —         |
| TC-ACR-004   | Three consecutive reminder executions generated only one email.                                                         | Pass   | —         |
| TC-ACR-005   | Empty cart generated zero reminders and no reminder timestamp.                                                          | Pass   | —         |

#### Suite Summary — Abandoned Cart Reminders

- Total Test Cases: 5
- Passed: 5
- Failed: 0
- Blocked: 0
- Pass Rate: 100%
- New Confirmed Defects: 0

#### Technical Validation — Email Notifications

- Configured inactivity threshold: 60 minutes.
- Configured scheduler interval: 15 minutes.
- Boundary values tested: 59, 60 and 61 minutes.
- Duplicate prevention results: 1, 0, 0.
- Empty cart reminders: 0.
- Email validation performed using Django's in-memory backend.
- Temporary test data rolled back after controlled tests.

**Execution Observation:** The initial TC-ACR-003 execution produced an unexpected reminder. Subsequent verification confirmed successful cart snapshot deletion and zero reminders after checkout. The initial anomaly was not reproduced, and its root cause remains undetermined. The candidate defect was not promoted to a confirmed defect.

**Limitations:** Automatic scheduler execution, concurrent reminder processing, live SMTP delivery and online payment cancellation scenarios were not validated within this suite.

**Conclusion:** All five planned test cases passed in their final recorded execution. The initial checkout anomaly remains documented for future regression testing.

### Test Suite 19 — Contact Form

**Execution Date:** 2026-12-19

**Environment:** Local QA

**Requirement:** REQ-019

**Test Techniques:** Functional Testing, Integration Testing, Negative Testing, Equivalence Partitioning

| Test Case ID | Actual Result                                                                                                               | Status | Defect ID |
| ------------ | --------------------------------------------------------------------------------------------------------------------------- | ------ | --------- |
| TC-CON-001   | Valid contact message successfully submitted, stored and captured by the local email backend, as reported during execution. | Pass   | —         |
| TC-CON-002   | Required fields correctly validated. Empty subject accepted as an optional field.                                           | Pass   | —         |
| TC-CON-003   | All three invalid email formats rejected by server-side validation.                                                         | Pass   | —         |
| TC-CON-004   | Success confirmation displayed and contact form redisplayed after submission, as reported during execution.                 | Pass   | —         |

#### Suite Summary — Contact Form

- Total Test Cases: 4
- Passed: 4
- Failed: 0
- Blocked: 0
- Pass Rate: 100%
- New Defects: 0

#### Technical Validation — Contact Form

- Contact endpoint: /contact/
- Email backend: Django file-based email backend.
- Valid form accepted: True.
- Empty name accepted: False.
- Empty email accepted: False.
- Empty message accepted: False.
- Empty subject accepted: True.
- Invalid email formats rejected: 3 out of 3.
- Server-side validation verified using ContactForm.

**Observations:** The contact form stores valid messages before attempting email notification. Email delivery failures may not be reflected in the success confirmation.

**Limitations:** Live SMTP delivery, email failure handling and administrator reply functionality were not validated within this suite. Browser submission and notification results were based on tester confirmation.

**Conclusion:** All four planned Contact Form test cases passed within the tested scenarios.

### Test Suite 20 — Administration Dashboard

**Execution Date:** 2026-12-19

**Environment:** Local QA

**Requirement:** REQ-020

**Test Techniques:** Functional Testing, CRUD Testing, Integration Testing, Negative Testing, Access Control Testing

| Test Case ID | Actual Result                                                                                                                                    | Status | Defect ID |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------ | ------ | --------- |
| TC-ADM-001   | Administrator successfully authenticated and accessed the required administration modules.                                                       | Pass   | —         |
| TC-ADM-002   | Test product successfully created, stored in the database and displayed in the public catalog. Four product sizes generated correctly.           | Pass   | —         |
| TC-ADM-003   | Product name, description, reference price and featured status successfully updated. Changes persisted and were reflected in the public catalog. | Pass   | —         |
| TC-ADM-004   | Test product and associated sizes successfully deleted. Product removed from the public catalog.                                                 | Pass   | —         |
| TC-ADM-005   | Discount code successfully created, activated and deactivated. Validity status correctly reflected the active state.                             | Pass   | —         |
| TC-ADM-006   | Unauthorized access to all five tested administration endpoints prevented for a non-admin user.                                                  | Pass   | —         |

#### Suite Summary — Administration Dashboard

- Total Test Cases: 6
- Passed: 6
- Failed: 0
- Blocked: 0
- Pass Rate: 100%
- New Defects: 0

#### Technical Validation — Administration Dashboard

- Administrator account: qa_admin.
- Non-admin test account: marian1.
- Temporary product: QA Test Pizza.
- Temporary product ID: 8.
- Initial reference price: 40.00 RON.
- Automatically generated small size price: 32.00 RON.
- Automatically generated medium size price: 40.00 RON.
- Automatically generated large size price: 50.00 RON.
- Automatically generated metru size price: 72.00 RON.
- Updated reference price: 45.00 RON.
- Product ID remained unchanged after modification.
- Test product existence after deletion: False.
- Remaining associated product sizes: 0.
- Original product count restored: 7.
- Test discount code: QA_ADMIN20.
- Discount validity before deactivation: True.
- Discount validity after deactivation: False.
- Unauthorized administration endpoints tested: 5.
- Unauthorized administration endpoints protected: 5.

**Observations:** Required product fields were correctly validated during product creation. Database verification confirmed successful CRUD operations and automatic product size generation. Public catalog updates were confirmed by the tester. A verification command initially referenced an incorrect model field and was corrected without requiring application changes.

**Limitations:** Testing was performed using an isolated QA database and temporary test data. Administrative access control verification covered the selected browser-accessible endpoints and did not constitute a comprehensive security audit.

**Conclusion:** All six planned Administration Dashboard test cases passed within the tested scenarios.

### Test Suite 21 — Responsive Design

**Execution Date:** 2026-12-19

**Environment:** Local QA

**Requirement:** REQ-021

**Test Techniques:** Responsive Testing, UI Testing, Usability Testing, Compatibility Testing, Exploratory Testing

| Test Case ID | Actual Result                                                                                               | Status | Defect ID |
| ------------ | ----------------------------------------------------------------------------------------------------------- | ------ | --------- |
| TC-UI-001    | Desktop layout displayed correctly at 1920x1080. No horizontal overflow detected on the homepage.           | Pass   | —         |
| TC-UI-002    | Tablet layout displayed correctly at 768x1024. No horizontal overflow detected on the homepage.             | Pass   | —         |
| TC-UI-003    | Mobile layouts displayed correctly at 360x800 and 422x993. No horizontal overflow detected on the homepage. | Pass   | —         |
| TC-UI-004    | Keyboard navigation, focus visibility and interaction with selected controls worked correctly.              | Pass   | —         |
| TC-UI-005    | Tested forms displayed consistent layouts, readable labels, accessible controls and validation messages.    | Pass   | —         |

#### Suite Summary — Responsive Design

- Total Test Cases: 5
- Passed: 5
- Failed: 0
- Blocked: 0
- Pass Rate: 100%
- New Defects: 0
- Test Environment Observations: 1

#### Technical Validation — Responsive Design

- Browser: Google Chrome.
- Responsive testing tool: Chrome Developer Tools.
- Desktop viewport: 1920x1080 CSS pixels.
- Tablet viewport: 768x1024 CSS pixels.
- Mobile viewport 1: 360x800 CSS pixels.
- Mobile viewport 2: 422x993 CSS pixels.
- Homepage horizontal overflow checks passed: 4 out of 4.
- Keyboard navigation verified using Tab, Shift+Tab, Enter and Space.
- Visual verification of the selected pages and forms confirmed by the tester.

#### Environment Observation — OBS-UI-001

| Field                  | Details                                                                                         |
| ---------------------- | ----------------------------------------------------------------------------------------------- |
| Observation ID         | OBS-UI-001                                                                                      |
| Category               | Test Environment                                                                                |
| Description            | Missing hero banner images caused HTTP 404 responses in the QA environment.                     |
| Root Cause             | Incomplete media files in the isolated QA media directory.                                      |
| Corrective Action      | Copied the required section images from the original media directory to the QA media directory. |
| Technical Verification | Image availability confirmed for all seven active hero sections.                                |
| Retest Result          | Pass                                                                                            |
| Application Defect     | Not established                                                                                 |
| Status                 | Resolved                                                                                        |

**Observations:** No horizontal overflow was detected on the homepage at any of the four tested viewport sizes. The missing banner images were associated with incomplete QA environment preparation rather than an established application defect.

**Limitations:** Responsive testing was performed using Chrome device emulation rather than physical mobile devices. Keyboard navigation testing was limited to selected interactions and did not constitute a comprehensive WCAG accessibility audit. Visual verification and the final image retest were confirmed by the tester.

**Conclusion:** All five planned Responsive Design test cases passed within the tested scenarios.

### Test Suite 22 — Basic Security and Access Control

**Execution Date:** 2026-12-19

**Environment:** Local QA

**Requirement:** REQ-022

**Test Techniques:** Negative Testing, Security Testing, Static Code Review, Integration Testing, Error Guessing

| Test Case ID | Actual Result                                                                                                                                                                | Status | Defect ID |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | --------- |
| TC-SEC-001   | CSRF middleware was enabled. A POST request without a CSRF token was rejected with HTTP 403. The database remained unchanged.                                                | Pass   | —         |
| TC-SEC-002   | Selected special-character inputs were handled correctly by Django ORM and authentication. No matching raw SQL patterns were identified in the reviewed application modules. | Pass   | —         |
| TC-SEC-003   | HTML markers were escaped correctly by Django templates and the product detail page. The original product description was restored after testing.                            | Pass   | —         |
| TC-SEC-004   | QA environment isolation, Stripe test credentials, Git ignore rules and selected sensitive file paths were verified successfully.                                            | Pass   | —         |
| TC-SEC-005   | The temporary user password was stored using PBKDF2-SHA256. Correct credentials were accepted and incorrect credentials were rejected.                                       | Pass   | —         |
| TC-SEC-006   | Logout removed authentication data and deleted the original session. Reuse of the old session identifier did not restore authentication.                                     | Pass   | —         |

#### Suite Summary — Basic Security and Access Control

- Total Test Cases: 6
- Passed: 6
- Failed: 0
- Blocked: 0
- Pass Rate: 100%
- New Defects: 0

#### Technical Validation — Basic Security and Access Control

**CSRF Protection:**

- CSRF middleware enabled.
- Session middleware enabled.
- Authentication middleware enabled.
- POST request without CSRF token rejected with HTTP 403.
- Database unchanged after rejected request.

**SQL Injection Resistance:**

- Selected special-character inputs processed without unexpected query results.
- Authentication attempt using the selected input rejected.
- User and product record counts remained unchanged.
- No matches found for the selected raw SQL patterns in the reviewed application modules.

**Cross-Site Scripting Resistance:**

- Django template autoescaping verified.
- Product detail page returned HTTP 200.
- Escaped HTML marker present in the rendered response.
- Raw HTML marker absent from the rendered response.
- No matches found for the selected unsafe template patterns.
- Original product description restored through transaction rollback.

**Sensitive Configuration Protection:**

- Isolated QA database verified.
- Isolated QA media directory verified.
- File-based QA email backend verified.
- Stripe test-mode credential prefixes verified.
- Background reminder scheduler disabled.
- All nine selected sensitive or environment-specific paths ignored by Git.
- No tracked files found within the selected sensitive paths.
- No Git history matches found for the four selected environment and database file paths.
- No credential values exposed in test output.

**Password Storage Security:**

- Password stored as a hash.
- Hash algorithm identified as PBKDF2-SHA256.
- Correct password accepted.
- Incorrect password rejected.
- Temporary test account removed through transaction rollback.

**Session Invalidation:**

- Authentication established successfully.
- Session existed before logout.
- Authentication data removed after logout.
- Original session deleted.
- Reuse of the old session identifier did not restore authentication.
- Temporary test account removed through transaction rollback.

**Observations:** All six selected security scenarios passed. The previously identified unauthorized order access defect remains outside the successful scope of these specific checks and must be considered in the overall release assessment.

**Limitations:** Testing was restricted to the local QA environment, selected inputs, application modules, template patterns and Git paths. Session invalidation was verified using the Django test client. These checks do not constitute a comprehensive penetration test, dependency vulnerability assessment or production security audit.

**Conclusion:** All six planned Basic Security and Access Control test cases passed within the tested scope. These results do not invalidate previously reported security defects or establish that the application is ready for unrestricted production deployment.
