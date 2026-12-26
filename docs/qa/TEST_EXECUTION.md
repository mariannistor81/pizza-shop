# Test Execution Report

## 1. Document Information

| Field                     | Details                                             |
| ------------------------- | --------------------------------------------------- |
| Project                   | Pizzashop                                           |
| Document ID               | TE-PIZZA-001                                        |
| Version | 1.7 |
| Author                    | Marian Nistor                                       |
| Role                      | Software Tester / QA Engineer (Portfolio Project)   |
| Created                   | 2026-12-19                                          |
| Last Updated | 2026-12-26 |
| Status | Final QA reconciliation approved for Local QA — documentation integration pending |
| Test Cycle | Cycle 01 + Post-Cycle Retesting + Final QA (Local QA approval recorded) |
| Application Baseline      | 1e1faeb                                             |
| Correction Branch         | `fix/BUG-PIZZA-001`                                   |
| Related Test Plan         | [TEST_PLAN.md](TEST_PLAN.md)                        |
| Related Test Cases        | [TEST_CASES.md](TEST_CASES.md)                      |
| Related RTM               | [RTM.md](RTM.md)                                    |
| Defect Reports            | [BUG_REPORTS.md](BUG_REPORTS.md)                    |
| Test Summary Report       | [TEST_SUMMARY_REPORT.md](TEST_SUMMARY_REPORT.md)    |
| Cycle 01 Completion Date  | 2026-12-19                                          |
| BUG-PIZZA-003 Retest Date | 2026-12-21                                          |
| BUG-PIZZA-002 Retest Date | 2026-12-23                                          |

### Revision History

| Version | Date       | Author        | Description                                                                                                                                                                                                                                     |
| ------- | ---------- | ------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1.0     | 2026-12-19 | Marian Nistor | Initial formal execution report covering 120 planned test cases across 22 test suites.                                                                                                                                                          |
| 1.1     | 2026-12-21 | Marian Nistor | Added post-cycle confirmation testing and targeted regression testing results for BUG-PIZZA-003, including automated tests, manual verification and Stripe test-mode payment validation. Preserved original Cycle 01 execution results.         |
| 1.2     | 2026-12-21 | Marian Nistor | Added post-integration verification record PIV-PIZZA-003-001, automated regression results, commit traceability and testing limitations.                                                                                                        |
| 1.3     | 2026-12-23 | Marian Nistor | Added post-cycle retest record RT-PIZZA-002-001, formal local retests, supplementary scenarios, CSRF verification, automated regression results, evidence, traceability and updated release assessment. Preserved historical execution results. |
| 1.4 | 2026-12-24 | Marian Nistor | Recorded BUG-PIZZA-002 integration, post-integration regression and closure; preserved historical formal results. |
| 1.5 | 2026-12-24 | Marian Nistor | Recorded BUG-PIZZA-001 local corrective verification, evidence and pending integration. |
| 1.6 | 2026-12-24 | Marian Nistor | Recorded BUG-PIZZA-001 integration, post-integration regression and closure disposition; preserved historical formal results. |
| 1.7 | 2026-12-26 | QA review | Recorded owner-approved Local QA reconciliation and release decision, scope limitations and preserved historical results. |

**Current revision notice:** Owner-approved Final QA reconciliation for application baseline `5b47099bf48be57b872f841ab6020a4f4d389748` (main). Refer to the final QA section for approved Local QA dispositions, evidence limitations and release decision. Earlier baseline, defect, status and metric statements remain historical where superseded. Documentation-only pull request review and integration remain pending.

## 2. Purpose

This document records the formal execution of manual test cases designed for the Pizzashop application, together with subsequent confirmation testing, targeted regression testing and automated test execution.

Its objectives are to:

- Record actual test results.
- Compare expected and actual application behavior.
- Track test execution progress.
- Collect reproducible test evidence.
- Identify and document software defects.
- Record defect confirmation testing and closure verification.
- Document automated test execution results.
- Evaluate regression risks following corrective development.
- Preserve historical execution results.
- Support regression testing and release readiness assessment.

### Execution Scope

This document distinguishes between historical formal execution and subsequent verification stages:

- Cycle 01 — Initial formal test execution completed on December 19, 2026, covering 120 planned test cases.
- Post-Cycle Retesting — Confirmation testing and targeted regression testing performed on December 21, 2026, following the resolution of BUG-PIZZA-003.

- Post-Integration Verification — BUG-PIZZA-003, December 21, 2026.
- Post-Cycle Retesting — BUG-PIZZA-002, December 23, 2026 (local correction branch; integration was pending at that time).

The original Cycle 01 execution results remain unchanged to preserve historical accuracy and defect traceability.

Post-cycle automated tests and manual verification scenarios are recorded separately from the original formal execution metrics.

The expanded test case catalog contains 125 designed test cases. This number does not imply that all 125 test cases have been formally executed.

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

### Post-Cycle Retesting Environment — BUG-PIZZA-003

| Component                      | Configuration                                                       |
| ------------------------------ | ------------------------------------------------------------------- |
| Retest Date                    | 2026-12-21                                                          |
| Tester                         | Marian Nistor                                                       |
| Operating System               | Windows                                                             |
| IDE                            | Visual Studio Code                                                  |
| Terminal                       | PowerShell                                                          |
| Python Environment             | Project virtual environment (venv)                                  |
| Correction Branch              | fix/BUG-PIZZA-003                                                   |
| Application Reference Baseline | 1e1faeb                                                             |
| Manual Testing Settings        | pizzashop.settings_qa                                               |
| Manual Testing Database        | db_qa.sqlite3                                                       |
| Media Directory                | media_qa                                                            |
| Email Backend                  | Django file-based email backend                                     |
| Email Output Directory         | qa_emails                                                           |
| Background Reminder Scheduler  | Disabled                                                            |
| Payment Environment            | Stripe Test Mode                                                    |
| Primary Browser                | Google Chrome                                                       |
| Browser Session Configuration  | Normal and independent incognito sessions                           |
| Application URL                | <http://127.0.0.1:8001/>                                            |
| QA Session Cookie              | pizzashop_qa_sessionid                                              |
| Automated Testing Framework    | Django TestCase and unittest.mock                                   |
| Automated Testing Database     | Django-managed temporary test database                              |
| Test Execution Type            | Confirmation, Targeted Regression, Security and Integration Testing |
| Integration Status             | Merged into main via PR #1 (6d0b094)                                |

Manual confirmation and regression testing were performed using the isolated local QA environment.

Automated tests were executed using Django's test runner and a temporary test database, separately from the persistent manual QA database.

Stripe API interactions were mocked in the relevant automated payment tests. A separate end-to-end payment scenario was successfully executed using Stripe Checkout in test mode.

Independent browser sessions were used to verify authorization boundaries between registered customers, guest customers and unauthenticated visitors.

All payment verification was restricted to test-mode transactions. No live financial transactions were performed.

The retest results apply to the local working version of the correction branch and do not establish production deployment readiness.

### Post-Cycle Retesting Environment — BUG-PIZZA-002

Local verification on December 23, 2026 used Windows, Python 3.14.5, Django 6.0.7, Chrome, VS Code and PowerShell, with `pizzashop.settings_qa` and the local server at <http://127.0.0.1:8001/>. The persistent QA database was `db_qa.sqlite3`; manual email verification used `qa_emails` and the file-based backend. Automated tests used Django-managed in-memory SQLite and the in-memory email backend. Additional CSRF checks used the persistent QA database with mandatory transaction rollback and temporary in-memory email delivery. The reset timeout was 259200 seconds (72 hours). Stripe interactions in the automated order tests were mocked.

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

### Post-Cycle Environment Readiness Checklist — BUG-PIZZA-003

**Verification Date:** 2026-12-21

| Check ID   | Verification                                                      | Result |
| ---------- | ----------------------------------------------------------------- | ------ |
| ENV-RT-001 | Git working tree clean before corrective development              | Pass   |
| ENV-RT-002 | Local main branch synchronized with remote before branch creation | Pass   |
| ENV-RT-003 | Dedicated correction branch created                               | Pass   |
| ENV-RT-004 | Django system checks completed successfully                       | Pass   |
| ENV-RT-005 | Isolated QA settings system checks completed successfully         | Pass   |
| ENV-RT-006 | Dedicated QA database configuration verified                      | Pass   |
| ENV-RT-007 | Dedicated QA media directory verified                             | Pass   |
| ENV-RT-008 | File-based email backend and output directory verified            | Pass   |
| ENV-RT-009 | Background reminder scheduler confirmed disabled                  | Pass   |
| ENV-RT-010 | Stripe test mode confirmed                                        | Pass   |
| ENV-RT-011 | Dedicated QA session cookie verified                              | Pass   |
| ENV-RT-012 | All existing database migrations confirmed applied                | Pass   |
| ENV-RT-013 | Isolated QA application server available on port 8001             | Pass   |

**Post-Cycle Environment Readiness Result:** 13/13 checks passed.

The isolated QA environment was confirmed suitable for the planned BUG-PIZZA-003 confirmation and targeted regression testing activities.

No database schema changes were required by the implemented correction.

Environment readiness checks are recorded separately from automated test results, manual retest scenarios and formal functional test execution metrics.

These checks do not constitute production environment validation.

### Post-Cycle Environment Readiness — BUG-PIZZA-002

Before retesting, the correction branch was created from synchronized main (`c2dc25b`), Django QA system checks reported no issues, migrations were applied, the local QA server was available, and a dedicated active account with a usable password was prepared. The QA database, email output, media and environment configuration were excluded from Git tracking at the time of verification. The file-based backend, reset timeout and separate QA cookies were confirmed. These readiness observations are not additional formal test executions.

## 5. Test Execution Status Definitions

| Status         | Definition                                                                   |
| -------------- | ---------------------------------------------------------------------------- |
| Not Run        | The test case has not been executed                                          |
| Pass           | Actual results match expected results                                        |
| Fail           | Actual results differ from expected results                                  |
| Blocked        | Execution cannot proceed because of a dependency or environmental limitation |
| Not Applicable | The test case does not apply to the confirmed testing scope                  |

## 6. Cycle 01 — Final Execution Summary

**Execution Completion Date:** 2026-12-19

**Application Reference Baseline:** 1e1faeb

The following metrics represent the original Cycle 01 execution results before corrective development and post-cycle defect retesting.

The original execution scope consisted of 120 planned test cases across 22 test suites.

These historical results remain unchanged to preserve execution traceability and provide a reference for subsequent defect resolution activities.

Post-cycle confirmation testing, targeted regression testing and automated test execution results are documented separately.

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

## 9. Cycle 01 — Test Execution Results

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

## 11. Cycle 01 — Execution Cycle Conclusion

**Assessment Date:** 2026-12-19

This section preserves the original release readiness assessment at the completion of Cycle 01, before corrective development and subsequent defect retesting.

The defect statuses, execution metrics and release recommendation recorded below reflect the application condition at that date.

Updated defect resolution and release readiness information is documented separately in the post-cycle retesting section.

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

## 12. Post-Cycle Retesting — BUG-PIZZA-003

### 12.1. Retest Information

| Field                          | Details                                              |
| ------------------------------ | ---------------------------------------------------- |
| Retest ID                      | RT-PIZZA-003-001                                     |
| Defect ID                      | BUG-PIZZA-003                                        |
| Defect Title                   | Unauthorized access to customer order details        |
| Original Failed Test Case      | TC-ORD-005                                           |
| Related Requirements           | REQ-008, REQ-015, REQ-022                            |
| Original Severity              | High                                                 |
| Original Priority              | P1                                                   |
| Security Classification        | IDOR / Broken Access Control                         |
| CWE Reference                  | CWE-639                                              |
| Retest Date                    | 2026-12-21                                           |
| Executed By                    | Marian Nistor                                        |
| Application Reference Baseline | 1e1faeb                                              |
| Correction Branch              | fix/BUG-PIZZA-003                                    |
| Environment                    | Isolated Local QA Environment                        |
| Testing Approach               | Risk-Based Testing                                   |
| Test Execution Type            | Confirmation Testing and Targeted Regression Testing |
| Retest Result                  | Passed within verified scenarios                     |
| Defect Status                  | Closed                                               |
| Integration Status             | Integrated into main via PR #1                       |

### 12.2. Retest Objectives

The primary objective of this retest was to verify that the corrective implementation prevents unauthorized access to customer orders while preserving legitimate order tracking and payment functionality.

The retest covered the following objectives:

- Confirm that registered customers can access their own orders.
- Confirm that registered customers cannot access orders belonging to other customers.
- Confirm that unauthenticated visitors cannot access registered customer orders.
- Verify that nonexistent order references return HTTP 404.
- Verify that guest customers can access orders associated with their originating browser session.
- Confirm that independent browser sessions cannot access unauthorized guest orders.
- Verify authorization enforcement on the payment initiation endpoint.
- Verify authorization enforcement on the payment confirmation endpoint.
- Confirm that legitimate online payment processing remains functional.
- Verify that successful Stripe test-mode payments update the corresponding order payment status.
- Identify potential regressions introduced by the corrective implementation.

The retest combined automated verification, manual browser testing, Stripe test-mode integration testing and database verification.

The results apply to the verified local scenarios and do not constitute a comprehensive application security assessment.

### 12.3. Implemented Correction

The corrective implementation introduced centralized server-side order authorization to prevent unauthorized access through predictable order identifiers.

| Modified File  | Modification                                                  |
| -------------- | ------------------------------------------------------------- |
| order/views.py | Centralized order authorization and guest session association |
| order/tests.py | Automated authorization and regression test coverage          |

#### Authorization Mechanism

A centralized helper function, `_get_authorized_order()`, was introduced to validate access to existing orders before returning order information or allowing payment-related operations.

The authorization rules are:

- Registered customer orders are accessible only to their authenticated owners.
- Guest orders are accessible only through a session containing the corresponding authorized order identifier.
- Unauthorized requests return HTTP 404.
- Nonexistent order references return HTTP 404.

Guest order identifiers are stored in the `guest_order_ids` session entry following successful guest order creation.

#### Protected Endpoints

| Endpoint                             | View Function    | Authorization                     |
| ------------------------------------ | ---------------- | --------------------------------- |
| `/order/{order_id}/`                 | order_detail     | Owner or authorized guest session |
| `/order/{order_id}/plateste/`        | initiate_payment | Owner or authorized guest session |
| `/order/{order_id}/plateste/succes/` | payment_success  | Owner or authorized guest session |

Authorization is evaluated before order details are displayed or payment-related processing is performed.

#### Implementation Considerations

- HTTP 404 was selected instead of HTTP 403 to avoid explicitly confirming the existence of unauthorized order references.
- Guest order authorization depends on the originating session remaining available.
- Guest orders created before the correction are not automatically associated with existing browser sessions.
- No database schema changes or additional migrations were required.
- Existing legitimate registered customer order access and payment workflows were preserved within the verified scenarios.

The correction was implemented and verified locally on the dedicated fix/BUG-PIZZA-003 branch.

The original retest was performed before integration. Subsequent integration into main and post-integration automated verification were completed on 2026-12-21. Production deployment remains outside the verified scope.

### 12.4. Automated Test Execution

**Execution Date:** 2026-12-21

**Test File:** order/tests.py

**Test Class:** OrderAuthorizationTests

**Testing Framework:** Django TestCase

**Supporting Tools:** Django Test Client, unittest.mock

**Database:** Django-managed temporary test database

#### Automated Test Results

| Test ID    | Automated Test Method                                    | Actual Result                                                                                                                                                         | Status |
| ---------- | -------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ |
| AT-ORD-001 | test_user_can_access_own_order                           | Authenticated order owner received HTTP 200.                                                                                                                          | Pass   |
| AT-ORD-002 | test_user_cannot_access_other_users_order                | Authenticated customer attempting to access another customer's order received HTTP 404.                                                                               | Pass   |
| AT-ORD-003 | test_anonymous_user_cannot_access_registered_users_order | Unauthenticated visitor received HTTP 404 when requesting a registered customer's order.                                                                              | Pass   |
| AT-ORD-004 | test_user_cannot_access_nonexistent_order                | Request for a nonexistent order returned HTTP 404.                                                                                                                    | Pass   |
| AT-ORD-005 | test_guest_can_access_own_order                          | Guest session containing the authorized order identifier received HTTP 200.                                                                                           | Pass   |
| AT-ORD-006 | test_guest_cannot_access_other_guests_order              | Guest session without the required order authorization received HTTP 404.                                                                                             | Pass   |
| AT-ORD-007 | test_user_cannot_initiate_payment_for_other_users_order  | Unauthorized payment initiation request returned HTTP 404.                                                                                                            | Pass   |
| AT-ORD-008 | test_user_cannot_access_other_users_payment_success      | Unauthorized payment confirmation request returned HTTP 404 and the order remained unpaid.                                                                            | Pass   |
| AT-ORD-009 | test_user_can_initiate_payment_for_own_order             | Authorized payment initiation returned HTTP 302 and stored the mocked Stripe Checkout session identifier.                                                             | Pass   |
| AT-ORD-010 | test_user_can_confirm_payment_for_own_order              | Authorized payment confirmation processed the mocked successful Stripe response and marked the order as paid.                                                         | Pass   |
| AT-ORD-011 | test_guest_checkout_assigns_order_to_session             | Guest checkout created the order and order item, associated the order with the originating session, cleared the cart and prevented access from an independent client. | Pass   |

#### Automated Execution Summary

| Metric                     |   Value |
| -------------------------- | ------: |
| Discovered Automated Tests |      11 |
| Executed Automated Tests   |      11 |
| Passed                     |      11 |
| Failed                     |       0 |
| Errors                     |       0 |
| Skipped                    |       0 |
| Execution Rate             | 100.00% |
| Pass Rate                  | 100.00% |

All 11 automated tests passed in the final execution.

The automated tests verified registered customer authorization, guest session authorization, nonexistent order handling, payment endpoint authorization and guest checkout integration.

Stripe API interactions were mocked in the authorized payment initiation and confirmation tests. These automated results do not independently establish successful communication with the external Stripe service.

The automated test identifiers are local execution reference identifiers and are separate from the formal manual test case identifiers defined in TEST_CASES.md.

#### Full Automated Regression Execution

The complete discovered project test suite was executed after the targeted order authorization tests passed.

| Execution Scope                    | Tests | Passed | Failed | Errors | Duration |
| ---------------------------------- | ----: | -----: | -----: | -----: | -------: |
| Order application test suite       |    11 |     11 |      0 |      0 |  9.311 s |
| Full discovered project test suite |    11 |     11 |      0 |      0 |  9.216 s |

**Final Django Test Runner Result:** OK.

The full project test execution discovered the same 11 automated tests as the targeted order application test execution.

Therefore, the full execution confirmed successful execution of all currently discovered automated tests but did not provide additional automated coverage of unrelated application modules.

The two execution runs must not be interpreted as 22 unique automated tests.

Automated test execution results are reported separately from the original Cycle 01 formal manual execution metrics.

### 12.5. Manual Retest Execution

**Execution Date:** 2026-12-21

**Executed By:** Marian Nistor

**Environment:** Isolated Local QA Environment

**Browser:** Google Chrome

**Application URL:** <http://127.0.0.1:8001/>

**Test Techniques:** Functional Testing, Negative Testing, Security Testing, Integration Testing and Equivalence Partitioning.

#### Manual Retest Results

| Retest ID | Verification Scenario                                                   | Test Data                               | Expected Result                                                                | Actual Result                                                                                                                                                                                                                                                                 | Status |
| --------- | ----------------------------------------------------------------------- | --------------------------------------- | ------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ |
| MT-001    | Authorized registered customer order access                             | Customer A, Order #7                    | HTTP 200                                                                       | Authenticated order owner successfully accessed the order details. HTTP 200 confirmed.                                                                                                                                                                                        | Pass   |
| MT-002    | Unauthorized access by another registered customer                      | Customer B, Order #7                    | HTTP 404                                                                       | Separate authenticated customer was denied access. HTTP 404 confirmed.                                                                                                                                                                                                        | Pass   |
| MT-003    | Unauthenticated access to a registered customer order                   | Anonymous session, Order #7             | HTTP 404                                                                       | Unauthenticated visitor was denied access. HTTP 404 confirmed.                                                                                                                                                                                                                | Pass   |
| MT-004    | Authorized guest checkout and order access                              | Guest session, Order #8                 | Successful checkout and HTTP 200                                               | Guest order was created successfully. Order details remained accessible after refreshing the page within the originating session.                                                                                                                                             | Pass   |
| MT-005    | Unauthorized access to a guest order                                    | Independent anonymous session, Order #8 | HTTP 404                                                                       | Guest order access was denied after establishing a new independent browser session. HTTP 404 confirmed.                                                                                                                                                                       | Pass   |
| MT-006    | Unauthorized payment initiation access                                  | Anonymous session, Order #7             | HTTP 404                                                                       | Payment initiation endpoint denied unauthorized access. HTTP 404 confirmed.                                                                                                                                                                                                   | Pass   |
| MT-007    | Unauthorized payment confirmation access                                | Anonymous session, Order #7             | HTTP 404                                                                       | Payment confirmation endpoint denied unauthorized access. HTTP 404 confirmed.                                                                                                                                                                                                 | Pass   |
| MT-008    | Authorized online payment workflow and payment initiation authorization | Customer A, Order #9, Stripe test mode  | Successful authorized payment and rejection of unauthorized payment initiation | Authorized customer completed the Stripe test payment. An independent anonymous request to the payment initiation endpoint was rejected with HTTP 404 before payment completion. The authorized customer returned to the order details page and the order was marked as paid. | Pass   |
| MT-009    | Unauthorized payment confirmation access for a paid online order        | Anonymous session, Order #9             | HTTP 404                                                                       | Payment confirmation endpoint denied unauthorized access to the paid online order. HTTP 404 confirmed.                                                                                                                                                                        | Pass   |

#### Manual Execution Summary

| Metric                           |   Value |
| -------------------------------- | ------: |
| Planned Manual Retest Scenarios  |       9 |
| Executed Manual Retest Scenarios |       9 |
| Passed                           |       9 |
| Failed                           |       0 |
| Blocked                          |       0 |
| Not Run                          |       0 |
| Execution Rate                   | 100.00% |
| Pass Rate                        | 100.00% |

All nine defined manual retest scenarios passed.

The original unauthorized order access behavior was not reproduced within the verified scenarios.

Legitimate registered customer access, guest checkout and authorized online payment functionality remained available.

Unauthorized access attempts against the three protected order endpoints returned HTTP 404.

#### Manual Testing Observations

- Separate authenticated customer accounts were used to verify registered customer authorization boundaries.
- Independent anonymous browser sessions were established by closing all existing incognito windows before opening a new incognito session.
- Guest order access was verified both within the originating session and from a new unauthorized session.
- Order #7 was a registered customer order using cash on delivery.
- Order #8 was created through guest checkout using cash on delivery.
- Order #9 was a registered customer order using online payment.
- Unauthorized payment initiation was additionally verified against Order #9 before successful payment completion.
- Unauthorized payment confirmation was additionally verified against Order #9 after successful payment completion.
- HTTP response statuses were confirmed using Django development server logs.
- The successful online payment state was additionally verified through a read-only database query.

#### Manual Testing Scope Clarification

The manual payment confirmation authorization requests did not include Stripe session identifiers.

The initial unauthorized payment endpoint checks used a cash-on-delivery order. Additional verification was performed against an actual online payment order in Stripe test mode.

The nine manual retest scenarios represent the specific verification activities completed on December 21, 2026.

They do not establish full execution of every step in the expanded formal regression test cases defined in TEST_CASES.md.

Detailed test case traceability and outstanding verification activities are documented separately.

### 12.6. Stripe Integration Verification

**Execution Date:** 2026-12-21

**Related Manual Retest:** MT-008

**Environment:** Isolated Local QA Environment

**Payment Provider:** Stripe

**Payment Environment:** Sandbox / Test Mode

#### Transaction Information

| Field                      | Details                           |
| -------------------------- | --------------------------------- |
| Order ID                   | 9                                 |
| Customer Type              | Authenticated registered customer |
| Product                    | Diavola Pizza                     |
| Product Size               | Medium                            |
| Quantity                   | 1                                 |
| Payment Method             | Online Card Payment               |
| Expected Order Total       | 34.00 RON                         |
| Stripe Checkout Amount     | 34.00 RON                         |
| Currency                   | RON                               |
| Payment Result             | Successful                        |
| Final Order Payment Status | Paid                              |
| Live Financial Transaction | No                                |

#### Integration Verification Results

| Verification ID | Verification                               | Actual Result                                                                                                     | Status |
| --------------- | ------------------------------------------ | ----------------------------------------------------------------------------------------------------------------- | ------ |
| STR-RT-001      | Online payment method selection            | Online card payment was selected successfully during checkout.                                                    | Pass   |
| STR-RT-002      | Order creation                             | Order #9 was created successfully.                                                                                | Pass   |
| STR-RT-003      | Authorized payment initiation              | Payment initiation endpoint returned HTTP 302 and redirected the authorized customer to Stripe Checkout.          | Pass   |
| STR-RT-004      | Stripe environment verification            | Stripe Checkout displayed the Sandbox indicator.                                                                  | Pass   |
| STR-RT-005      | Payment amount verification                | Stripe Checkout displayed 34.00 RON, matching the expected order total.                                           | Pass   |
| STR-RT-006      | Unauthorized payment initiation prevention | Independent anonymous request to the online order payment initiation endpoint returned HTTP 404.                  | Pass   |
| STR-RT-007      | Successful test payment                    | Stripe test-mode payment completed successfully.                                                                  | Pass   |
| STR-RT-008      | Payment confirmation redirect              | Payment confirmation endpoint returned HTTP 302 and redirected the authorized customer to the order details page. | Pass   |
| STR-RT-009      | Authorized order details access            | Order details page returned HTTP 200 after payment completion.                                                    | Pass   |
| STR-RT-010      | Payment status display                     | Order details page displayed the successful online payment indicator.                                             | Pass   |
| STR-RT-011      | Stored payment status verification         | Read-only database verification confirmed that the order was marked as paid.                                      | Pass   |
| STR-RT-012      | Stored Stripe session verification         | Stored Stripe Checkout session identifier matched the expected test-mode prefix.                                  | Pass   |

**Integration Verification Result:** 12/12 verification checkpoints passed.

These checkpoints represent individual observations within the MT-008 end-to-end payment scenario and are not counted as additional independent manual test cases.

#### Database Verification

A read-only Django shell query was executed using the isolated QA settings after successful payment completion.

The following stored values were confirmed:

| Database Verification            | Actual Value |
| -------------------------------- | ------------ |
| Order ID                         | 9            |
| Order Owner                      | marian1      |
| Payment Method                   | card_online  |
| Paid                             | True         |
| Grand Total                      | 34.00        |
| Stripe Test Session Prefix Valid | True         |

The stored order payment status confirmed that the successful Stripe test-mode payment was reflected in the application database.

No database records were modified by the verification query.

The complete Stripe Checkout session identifier and payment credentials are intentionally excluded from this report.

#### Integration Testing Limitations

- Payment verification was restricted to Stripe test mode.
- No live financial transactions were performed.
- The successful payment scenario was executed using an authenticated registered customer.
- Guest online payment was not manually verified during this retest.
- The Stripe Dashboard transaction record was not independently inspected during this retest.
- Declined payments, payment cancellation, concurrent payment requests, webhook replay and comprehensive payment idempotency were not retested within this scenario.
- Comprehensive Stripe session manipulation testing remains outside the completed retest scope.

#### Integration Conclusion

The authorized end-to-end online payment scenario passed within the verified scope.

The corrective authorization implementation preserved legitimate payment initiation, Stripe Checkout redirection, successful payment confirmation, order details access and database payment status updates.

Unauthorized payment initiation was prevented for the same online order.

The results provide targeted regression evidence for the corrected payment workflow but do not constitute comprehensive Stripe integration validation.

### 12.7. Test Case Traceability

The post-cycle retest results were mapped to the relevant requirements and formal test cases to establish traceability between the reported defect, corrective implementation and verification activities.

#### Requirement Traceability

| Requirement ID | Requirement Description           | Verification Scope                                                                                                               | Result                       |
| -------------- | --------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- | ---------------------------- |
| REQ-008        | Stripe payment integration        | Authorized payment initiation, successful test payment, payment confirmation and unauthorized payment endpoint access prevention | Passed within verified scope |
| REQ-015        | Order tracking                    | Registered customer authorization, guest order authorization and nonexistent order handling                                      | Passed within verified scope |
| REQ-022        | Basic security and access control | Prevention of unauthorized access to order details and payment endpoints                                                         | Passed within verified scope |

#### Formal Test Case Traceability

| Test Case ID | Verification Scope                                          | Automated Evidence                 | Manual Evidence        | Retest Assessment                      |
| ------------ | ----------------------------------------------------------- | ---------------------------------- | ---------------------- | -------------------------------------- |
| TC-ORD-001   | Order confirmation display                                  | AT-ORD-011                         | MT-004, MT-008         | Targeted regression passed             |
| TC-ORD-002   | Order details accuracy                                      | AT-ORD-001                         | MT-001, MT-008         | Targeted regression passed             |
| TC-ORD-004   | Nonexistent order reference                                 | AT-ORD-004                         | Not repeated manually  | Automated verification passed          |
| TC-ORD-005   | Unauthorized customer order access                          | AT-ORD-001, AT-ORD-002, AT-ORD-003 | MT-001, MT-002, MT-003 | Defect confirmation passed             |
| TC-ORD-006   | Unauthenticated registered customer order access prevention | AT-ORD-003                         | MT-003                 | Equivalent scenario passed             |
| TC-ORD-007   | Authorized guest order access                               | AT-ORD-005, AT-ORD-011             | MT-004                 | Equivalent scenario passed             |
| TC-ORD-008   | Unauthorized guest order access prevention                  | AT-ORD-006, AT-ORD-011             | MT-005                 | Equivalent scenario passed             |
| TC-PAY-001   | Online payment method selection                             | AT-ORD-009                         | MT-008                 | Targeted regression passed             |
| TC-PAY-002   | Successful Stripe test payment                              | AT-ORD-009, AT-ORD-010             | MT-008                 | Targeted integration regression passed |
| TC-PAY-007   | Unauthorized payment initiation prevention                  | AT-ORD-007                         | MT-006, MT-008         | Partial formal coverage                |
| TC-PAY-008   | Unauthorized payment confirmation access prevention         | AT-ORD-008                         | MT-007, MT-009         | Partial formal coverage                |

The traceability assessments describe the verification evidence obtained during post-cycle retesting.

They do not replace the original Cycle 01 execution statuses or automatically establish complete formal execution of the expanded test case procedures.

#### Traceability Assessment Definitions

| Assessment                             | Interpretation                                                                                            |
| -------------------------------------- | --------------------------------------------------------------------------------------------------------- |
| Defect confirmation passed             | The reported defect behavior was successfully retested within the verified scenarios.                     |
| Targeted regression passed             | Relevant functionality remained operational within the selected regression scope.                         |
| Automated verification passed          | The relevant behavior was verified through automated testing.                                             |
| Equivalent scenario passed             | The corresponding behavior was successfully verified before the expanded formal test case was documented. |
| Targeted integration regression passed | The relevant external integration workflow passed within the selected test scenario.                      |
| Partial formal coverage                | Relevant verification activities passed, but the complete formal test case procedure was not executed.    |

#### Outstanding Formal Verification Activities

| Test Case ID | Outstanding Verification                                                                                                                                                                                   |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| TC-ORD-005   | Repeat the complete formal procedure, including separate order creation for both registered test customers, if a new full formal execution record is required.                                             |
| TC-ORD-006   | Execute the newly documented formal procedure as a separately recorded test case.                                                                                                                          |
| TC-ORD-007   | Execute the newly documented formal procedure as a separately recorded test case.                                                                                                                          |
| TC-ORD-008   | Execute the newly documented formal procedure as a separately recorded test case.                                                                                                                          |
| TC-PAY-002   | Repeat the complete formal procedure, including Stripe Dashboard transaction verification and Django administration verification.                                                                          |
| TC-PAY-007   | Verify unauthorized payment initiation against an unpaid online order using both an anonymous session and a separate authenticated customer account.                                                       |
| TC-PAY-008   | Verify unauthorized payment confirmation against unpaid and paid online orders using both anonymous and separate authenticated customer sessions, and confirm that stored payment states remain unchanged. |

#### Formal Execution Status Preservation

The original Cycle 01 execution record for TC-ORD-005 remains Fail as historical evidence of BUG-PIZZA-003.

The subsequent defect confirmation result is recorded separately as passed within the verified scenarios.

The five additional regression test cases were documented after the completed retest activities.

| Additional Test Case | Formal Execution Status | Available Retest Evidence  |
| -------------------- | ----------------------- | -------------------------- |
| TC-ORD-006           | Not Run                 | Equivalent scenario passed |
| TC-ORD-007           | Not Run                 | Equivalent scenario passed |
| TC-ORD-008           | Not Run                 | Equivalent scenario passed |
| TC-PAY-007           | Not Run                 | Partial formal coverage    |
| TC-PAY-008           | Not Run                 | Partial formal coverage    |

The Not Run status indicates that a separate execution of the newly documented complete formal procedure has not yet been recorded.

It does not indicate an absence of verification evidence for the corresponding functionality.

The expanded test catalog contains 125 formal test cases. The original Cycle 01 execution metrics remain based on 120 formal test cases.

Automated tests, manual retest scenarios and integration verification checkpoints are maintained as separate execution records to prevent duplicate counting and inaccurate coverage reporting.

### 12.8. Retest Evidence

Evidence collected during the original defect investigation and subsequent retesting supports the verification results documented in this report.

#### Screenshot Evidence Register

| Evidence ID | Description                                                                                      | Related Reference                 | Evidence File                                                                                                                      |
| ----------- | ------------------------------------------------------------------------------------------------ | --------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| EV-003-001  | Original unauthorized access to customer order details                                           | BUG-PIZZA-003, TC-ORD-005         | [Original unauthorized access evidence](evidence/BUG-PIZZA-003_unauthenticated_access.png)                                         |
| EV-003-002  | Unauthorized payment confirmation request rejected with HTTP 404 after corrective implementation | BUG-PIZZA-003, MT-009, TC-PAY-008 | [Payment confirmation authorization retest evidence](evidence/BUG-PIZZA-003_retest_unauthorized_payment_confirmation_20261221.png) |

#### Technical Verification Evidence

| Evidence ID | Evidence Source                           | Verification Result                                                                                          |
| ----------- | ----------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| EV-003-003  | Git diff inspection                       | Centralized authorization and guest session association changes reviewed.                                    |
| EV-003-004  | Django system check output                | No system check issues identified.                                                                           |
| EV-003-005  | QA environment configuration verification | Isolated database, email backend, scheduler configuration and Stripe test mode confirmed.                    |
| EV-003-006  | Targeted automated test runner output     | All 11 order authorization tests passed.                                                                     |
| EV-003-007  | Full project test runner output           | All 11 discovered automated tests passed.                                                                    |
| EV-003-008  | Django development server logs            | Expected HTTP 200, HTTP 302 and HTTP 404 responses observed during manual retesting.                         |
| EV-003-009  | Stripe Checkout Sandbox interface         | Successful test-mode payment workflow and expected amount verified.                                          |
| EV-003-010  | Read-only Django shell output             | Order #9 payment status confirmed as Paid, with a total of 34.00 RON and a valid Stripe test session prefix. |

The technical verification evidence was observed during the corrective development and retesting activities.

The results are summarized in this report. Separate archived evidence files are not currently referenced for every technical verification activity.

#### Evidence Handling and Security

- Evidence was collected within the local development and isolated QA environments.
- Payment testing was restricted to Stripe test mode.
- Complete Stripe session identifiers, API credentials and authentication secrets are excluded from the report.
- Both BUG-PIZZA-003 screenshots underwent visual privacy review, anonymization where required, and PNG metadata removal on 2026-12-21.
- Original defect evidence is retained to preserve historical traceability.
- Retest evidence is maintained separately from the original defect reproduction evidence.

The screenshot and technical verification records support the documented retest conclusion within the verified scope.

### 12.9. Retest Limitations

The following limitations apply to the BUG-PIZZA-003 post-cycle retesting activities.

#### Environment Limitations

- Retesting was performed in a local development and isolated QA environment.
- Manual browser verification was performed using Google Chrome.
- Additional browser and physical device compatibility testing was not performed during this retest.
- Production environment behavior was not verified.
- The correction was tested locally before integration and the automated regression suite was repeated successfully on main after integration.

#### Automated Testing Limitations

- Automated testing was limited to the 11 implemented order authorization and regression tests.
- The full discovered project test suite contained the same 11 automated tests.
- Automated coverage of unrelated application modules was not established.
- Stripe API interactions were mocked in the relevant automated payment tests.
- Code coverage percentages were not measured during this retest.

#### Authorization and Guest Session Limitations

- Guest order access depends on the originating browser session remaining available.
- Guest orders created before the corrective implementation are not automatically associated with authorized sessions.
- Guest order recovery after session expiration or loss was not implemented as part of this correction.
- Comprehensive session security, session fixation and session hijacking testing was outside the completed retest scope.
- The verified authorization scenarios do not constitute a comprehensive penetration test.

#### Payment Integration Limitations

- External payment verification was restricted to Stripe test mode.
- No live financial transactions were performed.
- Guest online payment was not manually verified.
- Stripe Dashboard transaction verification was not independently performed during this retest.
- Unauthorized payment confirmation requests were tested without Stripe session identifiers.
- Comprehensive Stripe session manipulation, webhook replay, concurrent payment processing and payment idempotency testing were outside the completed retest scope.

#### Formal Execution Limitations

- The original Cycle 01 execution results remain unchanged.
- The five additional formal regression test cases were documented after the completed retest activities.
- Equivalent verification evidence does not automatically establish complete formal test case execution.
- TC-PAY-007 and TC-PAY-008 have partial formal verification coverage.
- Full regression execution of all 125 currently documented formal test cases was not performed.
- No additional defect closure is claimed for BUG-PIZZA-001 or BUG-PIZZA-002.

#### Evidence Limitations

- Two screenshot evidence files are available for the original defect and subsequent retest.
- Separate archived evidence files are not available for every recorded technical verification activity.
- Screenshot file availability does not independently establish evidence content accuracy or publication safety.
- Visual privacy review and PNG metadata removal were completed for both BUG-PIZZA-003 screenshots. All customer and delivery data in order #5 were confirmed fictional by the project owner. PNG metadata removal and pixel integrity checks passed. Historical evidence was identified in commit abf9b06 on origin/main; no history rewrite is required for the fictional order data.

#### Residual Risk Assessment

The corrective implementation and completed retesting provide evidence that the original unauthorized order access defect has been resolved within the verified scenarios.

Residual risks remain associated with unverified authorization scenarios, guest session lifecycle behavior, broader payment security and unverified production behavior.

The successful retest does not establish complete application security, comprehensive regression coverage or production release readiness.

These limitations must be considered when interpreting the defect closure decision and subsequent release readiness assessments.

### 12.10. Retest Conclusion

The following assessment is historical and reflects the December 21, 2026 BUG-PIZZA-003 retest stage. See Section 14 for the subsequent BUG-PIZZA-002 assessment.

**Assessment Date:** 2026-12-21

**Retest ID:** RT-PIZZA-003-001

**Defect ID:** BUG-PIZZA-003

#### Consolidated Retest Results

| Verification Area                           | Total | Passed | Failed |
| ------------------------------------------- | ----: | -----: | -----: |
| Post-cycle environment readiness checks     |    13 |     13 |      0 |
| Unique automated tests                      |    11 |     11 |      0 |
| Manual retest scenarios                     |     9 |      9 |      0 |
| Stripe integration verification checkpoints |    12 |     12 |      0 |
| Screenshot file availability checks         |     2 |      2 |      0 |

All recorded verification activities passed within their respective execution scopes.

The verification categories are reported independently because they represent different types of testing and supporting verification activities.

Stripe integration checkpoints are part of the manual payment scenario and must not be counted as additional independent test cases.

#### Defect Closure Assessment

| Closure Criterion                                                                      | Result |
| -------------------------------------------------------------------------------------- | ------ |
| Original unauthorized access behavior no longer reproducible within verified scenarios | Met    |
| Registered customer authorization verified                                             | Met    |
| Guest session authorization verified                                                   | Met    |
| Payment initiation authorization verified                                              | Met    |
| Payment confirmation authorization verified                                            | Met    |
| Legitimate order access preserved                                                      | Met    |
| Authorized online payment workflow preserved                                           | Met    |
| Automated authorization and regression tests passed                                    | Met    |
| Manual retest scenarios passed                                                         | Met    |
| Retest evidence documented                                                             | Met    |
| Retest limitations documented                                                          | Met    |

The corrective implementation successfully addressed the reported unauthorized order access vulnerability within the verified scenarios.

No additional confirmed defects were identified during the completed targeted retest activities.

**Final Retest Result:** Pass within verified scope.

**Final Defect Status:** Closed.

**Closure Date:** 2026-12-21.

**Integration Status:** Integrated into main via PR #1.

The defect closure decision applies to the corrective implementation verified locally on the dedicated correction branch.

#### Updated Defect Resolution Status

| Defect ID     | Severity | Priority | Cycle 01 Status | Current Status |
| ------------- | -------- | -------- | --------------- | -------------- |
| BUG-PIZZA-001 | Medium   | P3       | New             | New            |
| BUG-PIZZA-002 | High     | P2       | New             | New            |
| BUG-PIZZA-003 | High     | P1       | New             | Closed         |

#### Defect Resolution Progress

| Metric                      | Cycle 01 Completion | Post-Cycle Assessment |
| --------------------------- | ------------------: | --------------------: |
| Total Reported Defects      |                   3 |                     3 |
| Unresolved Critical Defects |                   0 |                     0 |
| Unresolved High Defects     |                   2 |                     1 |
| Unresolved Medium Defects   |                   1 |                     1 |
| Unresolved Low Defects      |                   0 |                     0 |
| Total Unresolved Defects    |                   3 |                     2 |
| Closed Defects              |                   0 |                     1 |
| Defect Closure Rate         |               0.00% |                33.33% |

#### Updated Release Readiness Assessment

| Assessment Criterion                               | Current Result               |
| -------------------------------------------------- | ---------------------------- |
| BUG-PIZZA-003 corrective verification              | Passed within verified scope |
| Remaining unresolved Critical defects              | 0                            |
| Remaining unresolved High defects                  | 1                            |
| Remaining unresolved Medium defects                | 1                            |
| Zero unresolved Critical or High defects criterion | Not Met                      |
| Additional formal regression execution             | Pending                      |
| Correction branch integration                      | Completed - PR #1            |
| Post-integration regression verification           | Pass - 11/11 automated tests |
| Production environment validation                  | Not Performed                |

**Current Release Recommendation:** NO-GO.

Although BUG-PIZZA-003 was successfully resolved and closed within the verified local scope, BUG-PIZZA-001 and BUG-PIZZA-002 remain unresolved.

The remaining High-severity defect prevents satisfaction of the established release exit criteria.

The application is therefore not recommended for release at this stage.

#### Recommended Next Actions

1. Complete documentation and evidence review for BUG-PIZZA-003.
2. Completed: integrated the verified correction into main through Pull Request #1.
3. Completed: post-integration automated regression and Django system checks passed.
4. Implement and verify the correction for BUG-PIZZA-002.
5. Implement and verify the correction for BUG-PIZZA-001.
6. Execute the outstanding formal regression test procedures.
7. Update requirements traceability and defect resolution records.
8. Reassess release readiness against the established exit criteria.

#### Final Statement

The post-cycle retest successfully confirmed the correction of BUG-PIZZA-003 within the documented verification scope.

The original Cycle 01 execution results remain preserved as historical records.

Defect closure represents verified corrective progress but does not establish complete application security or production release readiness.

Further corrective development, integration and regression verification are required before a GO release recommendation can be considered.

---

## 13. Post-Integration Verification — BUG-PIZZA-003

### 13.1. Execution Information

| Field                        | Value                                 |
| ---------------------------- | ------------------------------------- |
| Verification ID              | PIV-PIZZA-003-001                     |
| Related retest               | RT-PIZZA-003-001                      |
| Execution date               | 2026-12-21                            |
| Executed by                  | Marian Nistor                         |
| Defect ID                    | BUG-PIZZA-003                         |
| Pull Request                 | #1                                    |
| Correction branch            | fix/BUG-PIZZA-003                     |
| Target branch                | main                                  |
| Correction commit            | 7659256                               |
| Evidence sanitization commit | 370d933                               |
| Merge commit                 | 6d0b094                               |
| Environment                  | Isolated Local QA                     |
| Django settings              | pizzashop.settings_qa                 |
| Verification type            | Post-Integration Automated Regression |
| Overall result               | PASS                                  |

### 13.2. Verification Results

| Verification ID | Verification activity          | Actual result                   | Status |
| --------------- | ------------------------------ | ------------------------------- | ------ |
| PIV-001         | Pull Request integration       | Successfully merged into main   | Pass   |
| PIV-002         | Local main synchronization     | Up to date with origin/main     | Pass   |
| PIV-003         | Commit history verification    | Both original commits preserved | Pass   |
| PIV-004         | Working tree verification      | Clean before test execution     | Pass   |
| PIV-005         | Django system check            | Zero issues identified          | Pass   |
| PIV-006         | Automated regression execution | 11 of 11 tests passed           | Pass   |

**Verification checklist result:** 6/6 PASS.

### 13.3. Automated Regression Results

Execution commands:

    python manage.py check --settings=pizzashop.settings_qa
    python manage.py test --settings=pizzashop.settings_qa -v 2

| Metric             | Pre-Integration | Post-Integration |
| ------------------ | --------------: | ---------------: |
| Tests executed     |              11 |               11 |
| Passed             |              11 |               11 |
| Failed             |               0 |                0 |
| Errors             |               0 |                0 |
| Pass rate          |            100% |             100% |
| Execution duration |         9.279 s |          9.268 s |
| Overall result     |            PASS |             PASS |

Observed post-integration output:

    Ran 11 tests in 9.268s

    OK
    Destroying test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...

Django system check output:

    System check identified no issues (0 silenced).

### 13.4. Scope and Limitations

- The existing 11 automated tests were repeated on the integrated main branch.
- No regressions were detected within the executed automated test scope.
- The six verification checklist items are not additional automated test cases.
- Repeated executions must not be counted as additional unique test cases.
- The nine manual retest scenarios were completed before integration.
- Manual browser retesting and Stripe Sandbox payment were not repeated after integration.
- Five newly designed formal regression procedures remain Not Run.
- A complete 125-case regression cycle has not been performed.
- No GitHub CI check results were recorded for Pull Request #1.
- Production validation remains outside the verified scope.

### 13.5. Final Integration Conclusion

BUG-PIZZA-003 was successfully corrected, retested, documented, committed, and integrated into main through Pull Request #1.

Post-integration automated regression and Django system checks passed on merge commit 6d0b094.

**Defect status:** Closed within verified QA scope.

**Integration status:** Completed.

**Post-integration verification status:** PASS within the executed scope.

**Remaining unresolved defects:** BUG-PIZZA-002 and BUG-PIZZA-001.

**Defect closure rate:** 33.33% (1 of 3 reported defects).

**Overall release recommendation:** NO-GO.

The successful integration of BUG-PIZZA-003 does not constitute production release approval.

## 14. Post-Cycle Retesting — BUG-PIZZA-002

### 14.1. Retest Information

| Attribute | Value |
| --- | --- |
| Retest ID | RT-PIZZA-002-001 |
| Date | 2026-12-23 |
| Tester | Marian Nistor |
| Defect | BUG-PIZZA-002 |
| Severity / Priority | High / P2 |
| Correction branch | fix/BUG-PIZZA-002 |
| Branch starting baseline | c2dc25b |
| Environment | Local QA |
| Result | Pass within executed scope |
| Defect status at local retest | Retest Passed – Pending Integration |

### 14.2. Retest Objectives

Confirm restoration of the password recovery workflow, generic responses for unknown accounts, valid password changes, rejection of invalid, used and expired tokens, password validation and representative CSRF protection. Check regression of existing order authorization tests without claiming complete application or security coverage.

### 14.3. Implemented Correction

The original recovery GET returned HTTP 500 with TemplateDoesNotExist for `accounts/password_reset_form.html`. Six missing templates were supplied under `templates/accounts/`: `password_reset_form.html`, `password_reset_done.html`, `password_reset_confirm.html`, `password_reset_complete.html`, `password_reset_email.txt` and `password_reset_subject.txt`. Existing Django password reset routes were retained. The QA reset email link was verified against the local origin after correction. Fifteen automated password recovery tests were added in `accounts/tests.py`. At the local retest stage, integration had not yet occurred.

### 14.4. Formal Test Case Retesting

| Case | Cycle 01 | Local retest | Observed result | Evidence |
| --- | --- | --- | --- | --- |
| TC-PWD-001 | Fail | Pass (adapted) | Recovery form accessible; registered request produced one reset email with valid local link | EV-002-002, EV-002-003 |
| TC-PWD-002 | Blocked | Pass (adapted) | Unknown address received the same visible generic confirmation; no new email file | EV-002-003 |
| TC-PWD-003 | Blocked | Pass | Matching new password accepted; old login rejected and new login accepted | EV-002-004 |
| TC-PWD-004 | Blocked | Pass | Modified token rejected; existing password remained valid | EV-002-005 |
| TC-PWD-005 | Blocked | Pass | Previously used token rejected; updated password remained valid | EV-002-006 |
| TC-PWD-006 | Blocked | Pass | Mismatched passwords rejected; existing password remained valid | EV-002-007 |

**Result:** 6/6 local retests passed. TC-PWD-001 and TC-PWD-002 used file-based email verification instead of the original SMTP procedure. Real SMTP delivery remains unverified. Historical Fail and Blocked records remain unchanged. Screenshots were collected during supplemental evidence runs and do not independently establish every procedural assertion.

### 14.5. Supplementary Test Execution

| Scenario | Observed result | Checkpoints | Result |
| --- | --- | --- | --- |
| ST-PWD-001 | Empty email rejected; email inventory unchanged | 7/7 | Pass |
| ST-PWD-002 | Invalid email format rejected; email inventory unchanged | 7/7 | Pass |
| ST-PWD-003 | Matching weak numeric password rejected by minimum length, common password and numeric validators | 11/11 | Pass |
| ST-PWD-004 | Controlled expiry boundary verified; expired link rejected | 8/8 | Pass |
| ST-PWD-005 | Four representative missing or mismatched CSRF token submissions rejected | 7/7 | Pass |
| Total | Five supplementary scenarios | 40/40 | Pass |

Expiry boundary checks confirmed validity at ages 0, 259199 and 259200 seconds and rejection at 259201 seconds. An expired token was also tested at timeout plus 60 seconds without changing the system clock or timeout. Weak-password testing did not independently exercise the similarity validator. The initial ST-PWD-005 technical checks are nested within that scenario; the additional evidence verification below is separate and does not add a distinct scenario.

### 14.6. Additional CSRF Verification

| Stage | Passed |
| --- | --- |
| QA configuration and account baseline | 19/19 |
| Email baseline | 5/5 |
| Recovery: missing CSRF token | 13/13 |
| Recovery: mismatched CSRF token | 16/16 |
| Confirmation: missing CSRF token | 22/22 |
| Confirmation: mismatched CSRF token | 25/25 |
| Email integrity | 6/6 |
| Final account integrity | 20/20 |
| Total | 126/126 |

All four POST requests returned HTTP 403. Django Client enforced CSRF checks; mismatched tokens differed by one character. Confirmation scenarios used valid generated reset tokens and matching candidate passwords. Each scenario used atomic rollback and temporary in-memory email delivery. No email was generated; password hashes and last-login values remained unchanged before and after rollback. Confirmation tokens remained valid. The original backend was restored. The 14 file-based emails remained identical by name, size, UTC modification timestamp and SHA256. These 126 technical checks are not distinct formal cases. See EV-002-010.

### 14.7. Automated Regression Execution

| Run | Passed | Duration (seconds) |
| --- | --- | --- |
| Initial targeted | 15/15 | 9.801 |
| Initial full | 26/26 | 19.023 |
| Evidence targeted | 15/15 | 10.492 |
| Evidence full | 26/26 | 22.150 |
| Total | 82/82 | 61.466 |

Targeted command: `python manage.py test accounts.tests --settings=pizzashop.settings_qa --verbosity=2 --noinput`.

Full command: `python manage.py test --settings=pizzashop.settings_qa --verbosity=2 --noinput`.

The inventory contains 26 distinct tests: 11 PasswordResetTests, four PasswordResetCSRFTests and 11 OrderAuthorizationTests. Four suite runs passed. The evidence runs reported zero system-check issues, no failures or errors, successful exit codes and destruction of the temporary database. The full evidence run reported no skips. Repeated executions are not distinct tests; durations are not performance benchmarks. See EV-002-011 and EV-002-012.

### 14.8. Test Case and Requirements Traceability

| Formal case or supplementary scenario | Requirements | Automated references |
| --- | --- | --- |
| TC-PWD-001 | REQ-013, REQ-017 | AT-PWD-001, AT-PWD-002 |
| TC-PWD-002 | REQ-013, REQ-022 | AT-PWD-003 |
| TC-PWD-003 | REQ-013, REQ-010 | AT-PWD-004 |
| TC-PWD-004 | REQ-013, REQ-022 | AT-PWD-005 |
| TC-PWD-005 | REQ-013, REQ-022 | AT-PWD-006 |
| TC-PWD-006 | REQ-013 | AT-PWD-007 |
| ST-PWD-001 | REQ-013 | AT-PWD-008 |
| ST-PWD-002 | REQ-013 | AT-PWD-009 |
| ST-PWD-003 | REQ-013, REQ-022 | AT-PWD-010 |
| ST-PWD-004 | REQ-013, REQ-022 | AT-PWD-011 |
| ST-PWD-005 | REQ-013, REQ-022 | AT-PWD-012–015 |

AT-ORD-001–011 retain the existing order authorization mapping and provide targeted regression for REQ-008, REQ-015 and REQ-022. Automated references do not imply complete equivalence to every manual procedure. TC-ORD-006–008 and TC-PAY-007–008 remain formally Not Run. See [TEST_CASES.md](TEST_CASES.md) and [RTM.md](RTM.md). Formal design remains 125 cases and 179 associations across 22 requirements; supplementary and automated mappings are separate.

### 14.9. Retest Evidence

| Evidence ID | Description | File / availability |
| --- | --- | --- |
| EV-002-001 | Original HTTP 500 defect | Unavailable; historical observation retained |
| EV-002-002 | Recovery form | [Recovery form](evidence/BUG-PIZZA-002_retest_recovery_form_20261223.png) |
| EV-002-003 | Generic confirmation | [Generic confirmation](evidence/BUG-PIZZA-002_retest_generic_confirmation_20261223.png) |
| EV-002-004 | Successful reset | [Successful reset](evidence/BUG-PIZZA-002_retest_successful_password_reset_20261223.png) |
| EV-002-005 | Invalid token | [Invalid token](evidence/BUG-PIZZA-002_retest_invalid_token_20261223.png) |
| EV-002-006 | Used token | [Used token](evidence/BUG-PIZZA-002_retest_used_token_20261223.png) |
| EV-002-007 | Mismatched passwords | [Mismatched passwords](evidence/BUG-PIZZA-002_retest_mismatched_passwords_20261223.png) |
| EV-002-008 | Weak password | [Weak password](evidence/BUG-PIZZA-002_retest_weak_password_20261223.png) |
| EV-002-009 | Expired token | [Expired token](evidence/BUG-PIZZA-002_retest_expired_token_20261223.png) |
| EV-002-010 | Additional CSRF verification | [Additional CSRF verification](evidence/BUG-PIZZA-002_retest_csrf_verification_20261223.md) |
| EV-002-011 | Targeted regression | [Targeted regression](evidence/BUG-PIZZA-002_retest_targeted_regression_20261223.md) |
| EV-002-012 | Full regression | [Full regression](evidence/BUG-PIZZA-002_retest_full_regression_20261223.md) |

Eleven of twelve registered references were available (91.67%): eight PNG screenshots and three Markdown reports, totaling 656995 bytes after sanitization. All eleven available files passed the previously recorded local integrity verification. The original defect screenshot was unavailable and was not recreated as original evidence. ST-PWD-001 and ST-PWD-002 have no dedicated archived screenshot; their execution observations and automated references are retained. The weak-password screenshot was sanitized before local integrity verification. Historical image sanitization outside this defect scope is deferred. No live credentials or reset tokens are reproduced here.

### 14.10. Execution Observations and Limitations

- Local QA only; no production deployment, real SMTP delivery, comprehensive security assessment, timing-side-channel assessment or code coverage measurement.
- The full automated suite includes mocked Stripe interactions, not a new Stripe Sandbox end-to-end payment execution.
- Some manual evidence runs required correction of clipboard input, password entry or username-versus-email login input. Subsequent controlled verification passed; these observations did not establish new application defects.
- Reset tokens exposed during evidence collection were invalidated where applicable through successful login; clipboard cleanup was performed. No claim is made that historical logs or clipboard history were erased.
- Password validation messages included English text in the Romanian interface; this was recorded as an observation, not a confirmed new defect.
- Supplemental screenshots and technical checks support the retest but do not replace historical formal execution records. No independent review or CI verification was established; subsequent post-integration verification is recorded below.

### 14.11. Retest Conclusion

Six formal local retests and five supplementary scenarios passed. All 40 supplementary checkpoints and 126 additional CSRF checks passed. Four automated runs completed with 82/82 individual executions across 26 distinct tests. No new confirmed defect was identified within the executed scope.

**Defect status at local retest:** Retest Passed – Pending Integration.

Local retest success alone was not closure or release approval. Subsequent integration and closure verification are recorded in the final section.

### 14.12. Updated Execution and Release Readiness Assessment

| Metric | Cycle 01 historical | Expanded formal catalog (historical reconciliation) |
| --- | --- | --- |
| Designed cases | 120 | 125 |
| Executed | 114 | 114 |
| Pass | 112 | 112 |
| Fail | 2 | 2 |
| Blocked | 6 | 6 |
| Not Run | 0 | 5 |
| Execution rate | 95.00% | 91.20% |
| Pass rate | 98.25% | 98.25% |

The six local password recovery retests are reported separately and do not revise these historical metrics.

| Defect | Severity | Current status |
| --- | --- | --- |
| BUG-PIZZA-001 | Medium | New |
| BUG-PIZZA-002 | High | Closed |
| BUG-PIZZA-003 | High | Closed |

Defect closure rate: 2/3 (66.67%). Verified corrective progress: 2/3 (66.67%). Only BUG-PIZZA-001 (Medium) remains unresolved. Expanded historical execution remains below the 95% threshold.

**Overall release recommendation: NO-GO.**

Address BUG-PIZZA-001, execute outstanding formal cases and reassess release exit criteria before recommending release.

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

### Supplementary manual scenarios

Preconditions: isolated QA, valid QADISC10 (10%), QADISC20 (20%), QAFIX80 (80 RON); INVALIDQA999 verified absent. Use independent sessions for isolation and fictitious data for cash checkout.

| ID | Scenario | Procedure and expected result | AT-DISC suffixes | Screenshot references | Reported result |
| --- | --- | --- | --- | --- | --- |
| ST-DISC-001 | Explicit removal | Apply 10%; remove code; retain items and restore subtotal. | 001, 004, 005, 017 | EV-002, EV-003 | PASS |
| ST-DISC-002 | Valid replacement | Replace 10% with 20%; no stacking. | 006, 017 | EV-004 | PASS |
| ST-DISC-003 | Invalid replacement | Submit unknown code; retain valid code and total. | 007–010, 024 | EV-005 | PASS |
| ST-DISC-004 | Repeated application | Reapply same code; no compounding. | 003 | None | PASS |
| ST-DISC-005 | Partial removal | Remove one of two distinct items; retain discount. | 013 | None | PASS |
| ST-DISC-006 | Fixed discount AJAX | Reduce subtotal from above 80 RON to below 80; discount equals subtotal and total zero without manual refresh. | 018, 019 | None | PASS |
| ST-DISC-007 | Empty cart reset | Remove all items and add a new item; old code absent. | 011, 012, 014 | None | PASS |
| ST-DISC-008 | Session isolation | Use independent browser profiles; no discount transfer. | 015 | None | PASS |
| ST-DISC-009 | Checkout and order persistence | Remove discount, check checkout, submit QA cash order; no removed discount in order details. | 020 (checkout GET only) | None | PASS |

Manual results were reported without individual observed amounts or order ID. Screenshots were collected subsequently, not during the initial run. ST-DISC-004–009 have no dedicated screenshots.

### Automated inventory — cart/tests.py

| ID | Test method | Class | Full run |
| --- | --- | --- | --- |
| AT-DISC-001 | `test_at_disc_001_valid_percentage_discount` | CartDiscountTests | PASS |
| AT-DISC-002 | `test_at_disc_002_valid_fixed_discount` | CartDiscountTests | PASS |
| AT-DISC-003 | `test_at_disc_003_repeated_application` | CartDiscountTests | PASS |
| AT-DISC-004 | `test_at_disc_004_explicit_removal` | CartDiscountTests | PASS |
| AT-DISC-005 | `test_at_disc_005_removal_preserves_cart_and_note` | CartDiscountTests | PASS |
| AT-DISC-006 | `test_at_disc_006_valid_replacement` | CartDiscountTests | PASS |
| AT-DISC-007 | `test_at_disc_007_unknown_replacement` | CartDiscountTests | PASS |
| AT-DISC-008 | `test_at_disc_008_inactive_replacement` | CartDiscountTests | PASS |
| AT-DISC-009 | `test_at_disc_009_expired_replacement` | CartDiscountTests | PASS |
| AT-DISC-010 | `test_at_disc_010_empty_replacement` | CartDiscountTests | PASS |
| AT-DISC-011 | `test_at_disc_011_last_product_removal` | CartDiscountTests | PASS |
| AT-DISC-012 | `test_at_disc_012_quantity_updated_to_zero` | CartDiscountTests | PASS |
| AT-DISC-013 | `test_at_disc_013_partial_product_removal` | CartDiscountTests | PASS |
| AT-DISC-014 | `test_at_disc_014_empty_cart_application` | CartDiscountTests | PASS |
| AT-DISC-015 | `test_at_disc_015_session_isolation` | CartDiscountTests | PASS |
| AT-DISC-016 | `test_at_disc_016_get_removal_rejected` | CartDiscountTests | PASS |
| AT-DISC-017 | `test_at_disc_017_discount_controls_visible` | CartDiscountTests | PASS |
| AT-DISC-018 | `test_at_disc_018_ajax_quantity_recalculation` | CartDiscountTests | PASS |
| AT-DISC-019 | `test_at_disc_019_ajax_removal_recalculation` | CartDiscountTests | PASS |
| AT-DISC-020 | `test_at_disc_020_checkout_after_removal` | CartDiscountTests | PASS |
| AT-DISC-021 | `test_at_disc_021_missing_removal_csrf_token` | CartDiscountCSRFTests | PASS |
| AT-DISC-022 | `test_at_disc_022_mismatched_removal_csrf_token` | CartDiscountCSRFTests | PASS |
| AT-DISC-023 | `test_at_disc_023_valid_removal_csrf_token` | CartDiscountCSRFTests | PASS |
| AT-DISC-024 | `test_at_disc_024_missing_replacement_csrf_token` | CartDiscountCSRFTests | PASS |

The full suite also includes 15 password recovery and 11 order authorization tests. Cart fixtures use Beverage and seeded sessions; checkout AT-DISC-020 verifies GET context, not persisted order creation. Browser and cash order results are tester-reported.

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

### Environment and evidence

QA-FINAL-01/01A/02 confirmed the exact SHA, clean working tree, origin/main agreement, Git object integrity, Python 3.14.5, Django 6.0.7, dependency consistency and 50 versioned test methods. QA-FINAL-03A confirmed ancestry of corrective merges 6d0b094, e623f53 and 5966a3d; 19/19 referenced evidence files tracked and non-empty; QA database, media, email, cookies and scheduler isolation; configured Stripe test mode. QA-FINAL-04A reported zero Django system-check issues and no pending migrations. Neither test runs nor this documentation-only revision alter the evaluated application code.

### Reported automated runs

| Run | Executed | Passed | Failed / errors / skipped | Duration (s) |
| --- | ---: | ---: | --- | ---: |
| QA-FINAL-04B — existing order authorization | 11 | 11 | 0 / 0 / 0 | 9.310 |
| QA-FINAL-04C — temporary supplemental authorization | 6 | 6 | 0 / 0 / 0 | 5.286 |
| QA-FINAL-05 — full versioned regression | 50 | 50 | 0 / 0 / 0 | 20.203 |
| QA-FINAL-05A — temporary targeted verification | 6 | 6 | 0 / 0 / 0 | 3.107 |
| **Current session** | **73** | **73** | **0 / 0 / 0** | **37.906** |

50 distinct automated tests are versioned in the evaluated application baseline (24 cart, 15 accounts, 11 order). The supplemental scripts were executed inline and are not versioned application tests. Repeated runs and wrapper invocations are not new distinct tests. Earlier documents record 280/280 cumulative executions; a separately reported 380/380 is not reconciled against original run logs. Do not combine 380 with 73 or present an unverified lifetime total.

### Per-case reconciliation

| Formal case | Expanded historical status | Approved Local QA disposition | Final QA evidence |
| --- | --- | --- | --- |
| TC-DISC-005 | Blocked | PASS (technical) | QA-FINAL-05A: fresh cart 100 RON; QA10 twice; discount 10 RON and total 90 RON after each application. |
| TC-PWD-001 | Fail | PASS (adapted Local QA) | AT-PWD-001/002, QA-FINAL-05A: login recovery link, one captured file email, recipient and valid link; real SMTP not tested. |
| TC-PWD-002 | Blocked | PASS (adapted Local QA) | AT-PWD-003, QA-FINAL-05A: generic confirmation for known/unknown; no email file for unknown. Real SMTP not tested. |
| TC-PWD-003 | Blocked | PASS (technical) | AT-PWD-004: reset form, matching password, old login rejected and new login accepted. |
| TC-PWD-004 | Blocked | PASS (technical) | AT-PWD-005: mutated token rejected, password unchanged. |
| TC-PWD-005 | Blocked | PASS (technical) | AT-PWD-006, QA-FINAL-05A: used token rejected, updated password authenticates. |
| TC-PWD-006 | Blocked | PASS (technical) | AT-PWD-007, QA-FINAL-05A: mismatch rejected, original password authenticates. |
| TC-ORD-005 | Fail | PASS (technical) | QA-FINAL-04C: separate fictional orders and authenticated sessions; cross-owner 404, no fixture private values, own orders 200. |
| TC-ORD-006 | Not Run | PASS (technical) | QA-FINAL-04C: existing registered order; independent anonymous session 404, no fixture private values. |
| TC-ORD-007 | Not Run | PASS (technical) | QA-FINAL-04C: guest COD checkout created and repeat same-session requests 200 with item visible. |
| TC-ORD-008 | Not Run | PASS (technical) | QA-FINAL-04C: originating guest session 200; independent client 404, no fixture private values. |
| TC-PAY-007 | Not Run | PASS (technical) | QA-FINAL-04C: simulated unpaid online order; anonymous and other-customer requests 404, no monitored Stripe creation call, unchanged stored state. |
| TC-PAY-008 | Not Run | PASS (technical) | QA-FINAL-04C: four anonymous/other-customer and paid/unpaid combinations; 404; no monitored Stripe retrieval call; states unchanged. |

| Measure | Cycle 01 (original scope) | Expanded historical catalog | Approved Local Final QA reconciliation |
| --- | ---: | ---: | ---: |
| Formal cases | 120 | 125 | 125 |
| Pass | 112 | 112 | 125 |
| Fail | 2 | 2 | 0 |
| Blocked | 6 | 6 | 0 |
| Not Run | 0 | 5 | 0 |
| Not Applicable | 0 | 0 | 0 |
| Executed (Pass + Fail) | 114 | 114 | 125 |
| Execution rate | 95.00% | 91.20% | 100.00% |
| Pass rate | 98.25% | 98.25% | 100.00% |

The approved Local Final QA reconciliation carries forward 112 historical Pass results and assigns 13 adapted technical Pass dispositions based on the Final QA evidence. It does **not** represent a new full 125-case cycle or acceptance testing of production. The historical Cycle 01 and expanded-catalog records remain unchanged. The supplementary TC-PAY-002 end-to-end rerun remains outstanding; its Pass is historical only. The release owner explicitly accepted this reconciliation for Local QA on 2026-12-26.

### Evidence provenance and limits

- Local QA, Django Test Client and temporary in-memory SQLite; technical adaptations do not validate actual browser interactions for the adapted cases. No full fresh 125-case cycle.
- Stripe calls in the automated suites were mocked or blocked using intercepted Python socket operations and fake keys; simulated payment states establish endpoint authorization behavior, not an actual transaction. TC-PAY-002 complete Stripe test-mode transaction with Dashboard and Django Admin checks remains outstanding.
- File-based and in-memory email capture only; actual SMTP delivery is not verified.
- Favicon SVG well-formedness, homepage HTTP 200 and rendered icon link passed; browser display/caching not independently checked.
- No CI check configuration was detected in the repository, and no independent QA review, comprehensive security test, code coverage, load/performance or production deployment verification was established. Cross-browser and physical mobile-device coverage remain limited.
- The six-document archive hash matched the operator export; 19 linked evidence files were tracked and non-empty with recorded SHA256 values. One BUG-PIZZA-001 regression log hash matched the documented reference. The other binaries were not visually or semantically reviewed in this session. Current run results are summarized from operator-supplied terminal output; raw external logs have not been independently archived in this revision.

**Final release decision (owner-approved, 2026-12-26): GO for controlled Local QA & Portfolio Demonstration** using fictional data and non-live services. The owner explicitly accepted the technical adaptations, 112 historical Pass results carried forward, and documented residual risks. **NO-GO for unrestricted production release.** This is a scope-limited decision, not production deployment approval or evidence of complete acceptance coverage.
