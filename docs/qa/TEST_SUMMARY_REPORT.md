# Test Summary Report — Pizzashop

## 1. Document Information

| Field                          | Details                                             |
| ------------------------------ | --------------------------------------------------- |
| Document ID                    | TSR-PIZZA-001                                       |
| Version                        | 1.2                                                 |
| Project                        | Pizzashop                                           |
| Test Cycle                     | Cycle 01 + Post-Cycle Retesting                     |
| Author                         | Marian Nistor                                       |
| Role                           | Software Tester / QA Engineer (Portfolio Project)   |
| Report Date                    | 2026-12-19                                          |
| Environment                    | Local QA                                            |
| Application Reference Baseline | 1e1faeb                                             |
| Document Status                | Partial Defect Resolution — Release Not Recommended |
| Last Updated                   | 2026-12-21                                          |
| Correction Branch              | `fix/BUG-PIZZA-003`                                 |

### Revision History

| Version | Date       | Description                                                                                                                |
| ------- | ---------- | -------------------------------------------------------------------------------------------------------------------------- |
| 1.0     | 2026-12-19 | Original Cycle 01 summary and release assessment.                                                                          |
| 1.1     | 2026-12-21 | Added BUG-PIZZA-003 corrective verification, expanded test design, traceability validation and updated release assessment. |
| 1.2     | 2026-12-21 | Updated post-integration verification results, defect status, residual risks and release assessment.                       |

## 2. Executive Summary

This Test Summary Report presents the results of the first formal QA testing cycle for the Pizzashop web application.

The testing activities were conducted using a structured, risk-based approach covering functional testing, integration testing, negative testing, exploratory testing, responsive design verification and selected security checks.

A total of 120 formal test cases were documented across 22 test suites and mapped to 22 functional and non-functional requirements.

All planned test cases received a recorded status. Of these, 112 passed, two failed and six were blocked.

Although the quantitative execution and pass rate targets were achieved, unresolved high-severity defects prevent an unrestricted production release recommendation.

### Post-Cycle Executive Update — 2026-12-21

BUG-PIZZA-003 was corrected and closed within the verified local scope on `fix/BUG-PIZZA-003`. All 11 automated tests and nine manual retest scenarios passed, including a successful Stripe Sandbox payment. Integration into main was completed through Pull Request #1 on 2026-12-21. Post-integration automated regression passed (11/11) and Django system checks reported zero issues.

The expanded catalog contains 125 formal test cases across 22 suites, with 179 validated associations to 22 requirements. Five additional formal procedures remain Not Run. Historical Cycle 01 results are unchanged.

One of three reported defects is closed (33.33%). BUG-PIZZA-002 (High) and BUG-PIZZA-001 (Medium) remain unresolved. The current recommendation remains NO-GO.

## 3. Testing Objectives

- Verify the implemented application functionality.
- Validate selected end-to-end business workflows.
- Identify functional, usability and security defects.
- Establish traceability between requirements and test cases.
- Evaluate application quality against predefined exit criteria.
- Provide a documented release recommendation.

## 4. Test Scope

The formal test cycle covered the following application modules:

1. Homepage.
2. Product Catalog.
3. Product Details and Customization.
4. Shopping Cart.
5. Discount Codes.
6. Checkout.
7. Cash on Delivery.
8. Stripe Payment Integration.
9. User Registration.
10. Traditional Login and Logout.
11. Google Authentication.
12. Facebook Authentication.
13. Password Recovery.
14. Favorites Management.
15. Order Tracking.
16. Order Status Management.
17. Email Notifications.
18. Abandoned Cart Reminders.
19. Contact Form.
20. Administration Dashboard.
21. Responsive Design.
22. Basic Security and Access Control.

### Expanded Regression Scope

Five formal regression cases were added: TC-ORD-006, TC-ORD-007, TC-ORD-008, TC-PAY-007 and TC-PAY-008. The number of suites remains 22. These procedures are distinct from the completed targeted retest scenarios.

## 5. Test Environment

| Component             | Configuration                           |
| --------------------- | --------------------------------------- |
| Operating System      | Windows                                 |
| Programming Language  | Python 3.14.5                           |
| Web Framework         | Django 6.0.7                            |
| Database              | SQLite — isolated QA database           |
| Primary Browser       | Google Chrome                           |
| Local QA URL          | <http://127.0.0.1:8001>                 |
| Payment Integration   | Stripe Test Mode                        |
| Social Authentication | Google and Facebook QA configurations   |
| Email Testing         | File-based and in-memory email backends |
| Responsive Testing    | Chrome Developer Tools                  |
| Technical Testing     | Django Shell and Django Test Client     |
| Version Control       | Git and GitHub                          |
| Documentation         | Markdown                                |

The QA environment used isolated database and media directories.

External integration testing was restricted to authorized test configurations. No live payment transactions were included in the test scope.

### Post-Cycle Retest Environment

Manual retesting used `pizzashop.settings_qa`, `db_qa.sqlite3`, `media_qa`, file-based email capture in `qa_emails`, separate QA cookies and disabled background scheduling. Chrome normal and independent incognito sessions were used. Stripe test mode was verified. Automated Django TestCase execution used a temporary test database and mocked Stripe calls. The manual sandbox transaction was separate from mocked tests. All 13 retest environment readiness checks passed.

## 6. Test Deliverables

| Deliverable                      | File                   | Status    |
| -------------------------------- | ---------------------- | --------- |
| Test Plan                        | TEST_PLAN.md           | Completed |
| Test Cases                       | TEST_CASES.md          | Completed |
| Requirements Traceability Matrix | RTM.md                 | Completed |
| Test Execution Report            | TEST_EXECUTION.md      | Completed |
| Defect Reports                   | BUG_REPORTS.md         | Completed |
| Test Summary Report              | TEST_SUMMARY_REPORT.md | Completed |

## 7. Cycle 01 — Smoke Testing Results

| Metric              | Result |
| ------------------- | -----: |
| Planned Smoke Tests |     12 |
| Passed              |     12 |
| Failed              |      0 |
| Pass Rate           |   100% |

Smoke testing confirmed that the isolated QA environment was suitable for formal test execution.

Smoke test results are reported separately and are not included in the 120 formal test cases.

## 8. Cycle 01 — Formal Test Execution Results

| Metric                | Result |
| --------------------- | -----: |
| Planned Test Cases    |    120 |
| Recorded Test Results |    120 |
| Unique Test Cases     |    120 |
| Passed                |    112 |
| Failed                |      2 |
| Blocked               |      6 |
| Not Run               |      0 |
| Not Applicable        |      0 |
| Missing Test Cases    |      0 |
| Unexpected Test Cases |      0 |
| Duplicate Results     |      0 |

### Expanded Catalog Reconciliation

| Metric                          | Cycle 01 | Expanded catalog |
| ------------------------------- | -------: | ---------------: |
| Designed cases                  |      120 |              125 |
| Formally executed (Pass + Fail) |      114 |              114 |
| Pass                            |      112 |              112 |
| Fail                            |        2 |                2 |
| Blocked                         |        6 |                6 |
| Not Run                         |        0 |                5 |
| Not Applicable                  |        0 |                0 |
| Formal execution rate           |   95.00% |           91.20% |
| Pass rate among executed        |   98.25% |           98.25% |

The expanded column carries forward historical results; it is not a new execution cycle or a measurement of the corrected build. TC-ORD-005 retains its historical Fail result. Confirmation testing is recorded separately.

## 9. Cycle 01 — Test Results by Module

| Test Suite                        |   Total |    Pass |  Fail | Blocked |
| --------------------------------- | ------: | ------: | ----: | ------: |
| Homepage                          |       6 |       6 |     0 |       0 |
| Product Catalog                   |       6 |       6 |     0 |       0 |
| Product Details and Customization |       7 |       7 |     0 |       0 |
| Shopping Cart                     |       7 |       7 |     0 |       0 |
| Discount Codes                    |       5 |       4 |     0 |       1 |
| Checkout                          |       6 |       6 |     0 |       0 |
| Cash on Delivery                  |       4 |       4 |     0 |       0 |
| Stripe Payment Integration        |       6 |       6 |     0 |       0 |
| User Registration                 |       6 |       6 |     0 |       0 |
| Traditional Login and Logout      |       6 |       6 |     0 |       0 |
| Google Authentication             |       4 |       4 |     0 |       0 |
| Facebook Authentication           |       4 |       4 |     0 |       0 |
| Password Recovery                 |       6 |       0 |     1 |       5 |
| Favorites Management              |       6 |       6 |     0 |       0 |
| Order Tracking                    |       5 |       4 |     1 |       0 |
| Order Status Management           |       5 |       5 |     0 |       0 |
| Email Notifications               |       5 |       5 |     0 |       0 |
| Abandoned Cart Reminders          |       5 |       5 |     0 |       0 |
| Contact Form                      |       4 |       4 |     0 |       0 |
| Administration Dashboard          |       6 |       6 |     0 |       0 |
| Responsive Design                 |       5 |       5 |     0 |       0 |
| Basic Security and Access Control |       6 |       6 |     0 |       0 |
| **Total**                         | **120** | **112** | **2** |   **6** |

## 10. Cycle 01 — Quality Metrics

| Metric                             | Calculation     | Result |
| ---------------------------------- | --------------- | -----: |
| Test Case Status Coverage          | 120 / 120       |   100% |
| Execution Rate                     | (112 + 2) / 120 | 95.00% |
| Pass Rate                          | 112 / (112 + 2) | 98.25% |
| Failure Rate Among Executed Tests  | 2 / 114         |  1.75% |
| Blocked Test Rate                  | 6 / 120         |  5.00% |
| Passed Tests Against Total Planned | 112 / 120       | 93.33% |
| Requirement Design Coverage        | 22 / 22         |   100% |

Blocked test cases are excluded from the executed test pass rate.

Requirement design coverage represents the mapping of requirements to planned test cases and does not establish that every requirement has passed.

### Expanded Requirements Traceability

| Metric                           | Cycle 01 | Expanded catalog |
| -------------------------------- | -------: | ---------------: |
| Requirements                     |       22 |               22 |
| Mapped test cases                |      120 |              125 |
| Requirement-to-test associations |      167 |              179 |
| Requirements design coverage     |     100% |             100% |

Structural validation and exact mapping reconciliation passed on 2026-12-21: 179/179 matching associations, zero missing or unexpected associations, zero duplicate associations and zero mapping errors. Comprehensive semantic review and formal approval remain pending. Design coverage is not execution or code coverage.

## 11. Cycle 01 — Defect Summary

| Defect ID     | Description                                                | Severity | Priority | Status |
| ------------- | ---------------------------------------------------------- | -------- | -------- | ------ |
| BUG-PIZZA-001 | Applied discount code cannot be removed from shopping cart | Medium   | P3       | New    |
| BUG-PIZZA-002 | Password recovery page fails to load                       | High     | P2       | New    |
| BUG-PIZZA-003 | Unauthorized access to customer order details              | High     | P1       | New    |

### Defect Severity Distribution

| Severity | Count |
| -------- | ----: |
| Critical |     0 |
| High     |     2 |
| Medium   |     1 |
| Low      |     0 |
| Total    |     3 |

### Defect Resolution Status

| Status      | Count |
| ----------- | ----: |
| New         |     3 |
| In Progress |     0 |
| Resolved    |     0 |
| Closed      |     0 |

### Current Defect Status — 2026-12-21

| Defect        | Severity | Priority | Current status                                        |
| ------------- | -------- | -------- | ----------------------------------------------------- |
| BUG-PIZZA-001 | Medium   | P3       | New                                                   |
| BUG-PIZZA-002 | High     | P2       | New                                                   |
| BUG-PIZZA-003 | High     | P1       | Closed — integrated and automated regression verified |

Total reported: 3; closed: 1; unresolved: 2 (one High and one Medium). Closure rate = 1 / 3 x 100 = 33.33%. Original severity and priority distributions remain unchanged.

## 12. Cycle 01 — Failed and Blocked Test Cases

| Test Case ID | Status  | Related Defect |
| ------------ | ------- | -------------- |
| TC-DISC-005  | Blocked | BUG-PIZZA-001  |
| TC-PWD-001   | Fail    | BUG-PIZZA-002  |
| TC-PWD-002   | Blocked | BUG-PIZZA-002  |
| TC-PWD-003   | Blocked | BUG-PIZZA-002  |
| TC-PWD-004   | Blocked | BUG-PIZZA-002  |
| TC-PWD-005   | Blocked | BUG-PIZZA-002  |
| TC-PWD-006   | Blocked | BUG-PIZZA-002  |
| TC-ORD-005   | Fail    | BUG-PIZZA-003  |

## 13. Cycle 01 — Significant Findings

### Discount Code Management

An applied discount code could not be removed or replaced through the shopping cart interface.

The application retained the discount across cart changes and page refreshes.

The intended business behavior requires clarification before implementing a corrective change.

### Password Recovery

The password recovery page failed to load because required Django templates were missing.

This defect prevented verification of five additional password recovery scenarios.

### Unauthorized Order Access

Customer order information was accessible through predictable order references without sufficient authorization checks.

The issue was reproduced using another user account and an unauthenticated browser session.

The defect was classified as broken access control, associated with CWE-639, and assigned High severity and P1 priority.

### BUG-PIZZA-003 — Corrective Verification

The correction centralizes order authorization in `order/views.py`, restricts registered orders to their owners and guest orders to the session that created them, and protects order detail, payment initiation and payment confirmation endpoints. Unauthorized requests return HTTP 404. Automated regression tests were added in `order/tests.py`. No database migrations were required.

| Verification                      | Total | Passed | Failed |
| --------------------------------- | ----: | -----: | -----: |
| Environment readiness checks      |    13 |     13 |      0 |
| Unique automated tests            |    11 |     11 |      0 |
| Manual retest scenarios           |     9 |      9 |      0 |
| Stripe checkpoints within MT-008  |    12 |     12 |      0 |
| Evidence file availability checks |     2 |      2 |      0 |

Targeted and full Django test runs both passed the same 11 tests (9.311 s and 9.216 s respectively); they are not 22 distinct tests. Manual verification covered registered owner access, unauthorized registered and anonymous access, guest checkout and session isolation, unauthorized payment endpoints and successful authorized online payment.

Stripe Sandbox order #9 was verified at 34.00 RON, with successful return to order details, paid UI state, database `paid=True` and a test-session prefix. No live transaction was performed. The 12 checkpoints are part of MT-008, not additional tests.

| Formal case | Retest assessment          | Formal status     |
| ----------- | -------------------------- | ----------------- |
| TC-ORD-005  | Confirmation passed        | Fail (historical) |
| TC-ORD-006  | Equivalent scenario passed | Not Run           |
| TC-ORD-007  | Equivalent scenario passed | Not Run           |
| TC-ORD-008  | Equivalent scenario passed | Not Run           |
| TC-PAY-007  | Partial formal coverage    | Not Run           |
| TC-PAY-008  | Partial formal coverage    | Not Run           |

Retest ID: RT-PIZZA-003-001. Closure date: 2026-12-21. Evidence and detailed results: [TEST_EXECUTION.md](TEST_EXECUTION.md), [BUG_REPORTS.md](BUG_REPORTS.md), [RTM.md](RTM.md). Evidence files: [original reproduction](evidence/BUG-PIZZA-003_unauthenticated_access.png) and [unauthorized payment confirmation retest](evidence/BUG-PIZZA-003_retest_unauthorized_payment_confirmation_20261221.png). File availability, visual privacy review, anonymization where required, and PNG metadata removal were verified on 2026-12-21.

## 14. Test Environment Observations

### OBS-UI-001 — Missing QA Media Files

Missing hero banner images initially caused HTTP 404 responses in the isolated QA environment.

The required media files were copied into the QA media directory.

All seven active hero banner image references were verified, and the subsequent retest passed.

The issue was classified as an environment preparation observation rather than an established application defect.

### Abandoned Cart Reminder Observation

An initial unexpected reminder behavior was observed during checkout-related testing.

The issue was not reproduced during the controlled retest.

The final test result was recorded as Pass, with the initial observation retained for transparency.

Further monitoring and regression testing are recommended.

## 15. Cycle 01 — Exit Criteria Evaluation

| Exit Criterion                      | Target       | Actual | Result  |
| ----------------------------------- | ------------ | ------ | ------- |
| Test Execution Rate                 | At least 95% | 95.00% | Met     |
| Test Pass Rate                      | At least 95% | 98.25% | Met     |
| Requirement Design Coverage         | 100%         | 100%   | Met     |
| Unresolved Critical or High Defects | 0            | 2 High | Not Met |

The quantitative test execution and pass rate targets were achieved.

However, the unresolved high-severity defects prevent unconditional release approval.

### Current Exit Criteria Assessment

| Criterion                                | Current evidence                           | Assessment                                           |
| ---------------------------------------- | ------------------------------------------ | ---------------------------------------------------- |
| Execution rate >= 95%                    | Historical 95.00%; expanded catalog 91.20% | Historical target met; expanded catalog below target |
| Pass rate >= 95%                         | Historical 98.25%                          | Historical target met; no new full-cycle rate        |
| Requirements design coverage 100%        | 22/22                                      | Met                                                  |
| Zero unresolved Critical or High defects | One unresolved High                        | Not Met                                              |

The local correction does not establish a new release baseline. Release remains NO-GO.

## 16. Cycle 01 — Residual Risks

| Risk                                                     | Assessment         |
| -------------------------------------------------------- | ------------------ |
| Unauthorized disclosure of order information             | High               |
| Unavailable password recovery functionality              | High               |
| Inability to remove or replace applied discounts         | Medium             |
| Production deployment configuration not fully validated  | Not assessed       |
| External provider availability and approval requirements | Partially assessed |
| Physical mobile device compatibility                     | Not assessed       |
| Comprehensive security vulnerabilities                   | Not assessed       |

### Updated Residual Risks

| Risk                                 | Current assessment                                                                                    |
| ------------------------------------ | ----------------------------------------------------------------------------------------------------- |
| Unauthorized order disclosure        | Mitigated in verified QA scenarios; integration completed; broader security verification pending      |
| Guest order access                   | Session-dependent; legacy guest orders without an associated session are not automatically accessible |
| Password recovery unavailable        | High — unresolved                                                                                     |
| Discount removal                     | Medium — unresolved; intended behavior requires clarification                                         |
| Payment authorization and processing | Partial regression coverage; broader payment security and concurrency not assessed                    |
| Other Cycle 01 risks                 | Unchanged unless explicitly retested                                                                  |

## 17. Testing Limitations

- Testing was performed primarily in a local QA environment.
- Responsive testing used browser emulation rather than physical mobile devices.
- Stripe testing was limited to test-mode transactions.
- Social authentication testing was limited to authorized QA configurations.
- Email notification testing primarily used local capture or in-memory backends.
- Background scheduler timing and concurrency were not comprehensively tested.
- Selected security scenarios were verified, but no comprehensive penetration test was performed.
- Load testing and performance benchmarking were outside the formal scope.
- Full production deployment validation was outside the formal scope.
- Test design, execution and reporting were performed by the same portfolio project contributor.
- The application reference baseline was supplemented by local QA environment configuration and test data preparation.

### Post-Cycle Limitations

- The correction was verified locally and the automated regression suite passed on the integrated main branch. Production validation was not performed.
- The full automated suite discovered the same 11 tests; unrelated regression coverage and code coverage were not established.
- Guest online payment, Stripe dashboard reconciliation and all formal paid/unpaid and authenticated/anonymous combinations were not retested.
- Unauthorized confirmation requests did not include Stripe session IDs. Session manipulation, webhook replay, concurrency and idempotency were not comprehensively verified.
- Five new formal procedures remain Not Run; no complete 125-case regression cycle was performed.
- Both BUG-PIZZA-003 evidence files were visually reviewed and sanitized. All order #5 data were confirmed fictional. PNG metadata removal, pixel integrity and dimension preservation checks passed. Separate archival of all technical outputs remains pending.
- Comprehensive semantic traceability review and formal approval remain pending.

## 18. Recommended Corrective Actions

The original Cycle 01 actions to correct BUG-PIZZA-003 and perform targeted confirmation/regression have been completed within the verified local scope. Remaining actions:

1. Completed: BUG-PIZZA-003 integrated into main and post-integration automated verification passed.
2. Resolve BUG-PIZZA-002 by restoring the required password recovery templates and validating the complete workflow, including the failed case and five blocked cases.
3. Clarify discount code removal and replacement requirements, resolve BUG-PIZZA-001 and execute TC-DISC-005.
4. Execute the five new formal regression procedures and outstanding payment verification steps.
5. Perform targeted regression testing of affected modules and assess the need for a broader cycle.
6. Complete semantic traceability review and update the release assessment.

## 19. Release Recommendation

**Recommendation: NO-GO for unrestricted production release.**

Cycle 01 originally identified two unresolved High-severity defects. BUG-PIZZA-003 is now closed within the verified QA scope, with integration and post-integration automated verification completed. BUG-PIZZA-002 remains an unresolved High-severity defect and BUG-PIZZA-001 remains an unresolved Medium-severity defect.

Corrective development, confirmation testing, regression testing and reassessment of exit criteria are required before reconsidering production release readiness. The application may remain available for controlled local development and portfolio demonstration using fictional test data.

## 20. Test Closure Assessment

| Closure Activity                      | Status                                                       |
| ------------------------------------- | ------------------------------------------------------------ |
| Planned Test Cases Documented         | Completed                                                    |
| Requirements Traceability Established | Completed                                                    |
| Smoke Testing                         | Completed                                                    |
| Formal Test Case Status Recording     | Completed                                                    |
| Defect Documentation                  | Completed                                                    |
| Execution Record Reconciliation       | Completed                                                    |
| Duplicate Test Case Verification      | Completed                                                    |
| Quality Metrics Calculation           | Completed                                                    |
| Release Recommendation                | Completed                                                    |
| Defect Resolution                     | Partial — 1 of 3 closed                                      |
| Confirmation and Regression Testing   | BUG-PIZZA-003 local retest completed; remaining work pending |

Cycle 01 test execution and reporting activities are complete.

The application quality assessment remains subject to unresolved defects and the documented testing limitations.

Expanded test design and structural/exact RTM reconciliation are complete. Formal execution of the five additional procedures, remaining defect resolution, comprehensive semantic review and approval remain pending.

## 21. Final Conclusion

The first formal QA cycle established a structured and traceable assessment of the Pizzashop application.

A total of 120 planned test cases were addressed, with 112 passed, two failed and six blocked.

The achieved execution rate was 95.00%, and the pass rate among executed tests was 98.25%.

Three defects were documented, including two high-severity issues requiring corrective action.

The test cycle provides a documented foundation for subsequent defect resolution, confirmation testing, regression testing and continuous quality improvement.

### Updated Conclusion — 2026-12-21

BUG-PIZZA-003 corrective verification passed 11 automated tests and nine manual scenarios, including Stripe Sandbox verification. One of three defects is closed. The expanded design includes 125 cases and 179 validated associations. Historical Cycle 01 metrics remain unchanged. The remaining High-severity password recovery defect prevents a GO recommendation.

## 22. Report Approval

| Role           | Name          | Status         |
| -------------- | ------------- | -------------- |
| QA Responsible | Marian Nistor | Pending Review |
| Project Owner  | Marian Nistor | Pending Review |

**Final QA Recommendation:** NO-GO for unrestricted production release.
