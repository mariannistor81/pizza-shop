# Test Summary Report — Pizzashop

## 1. Document Information

| Field                          | Details                                           |
| ------------------------------ | ------------------------------------------------- |
| Document ID                    | TSR-PIZZA-001                                     |
| Version                        | 1.0                                               |
| Project                        | Pizzashop                                         |
| Test Cycle                     | Cycle 01                                          |
| Author                         | Marian Nistor                                     |
| Role                           | Software Tester / QA Engineer (Portfolio Project) |
| Report Date                    | 2026-12-19                                        |
| Environment                    | Local QA                                          |
| Application Reference Baseline | 1e1faeb                                           |
| Document Status                | Completed — Release Not Recommended               |

## 2. Executive Summary

This Test Summary Report presents the results of the first formal QA testing cycle for the Pizzashop web application.

The testing activities were conducted using a structured, risk-based approach covering functional testing, integration testing, negative testing, exploratory testing, responsive design verification and selected security checks.

A total of 120 formal test cases were documented across 22 test suites and mapped to 22 functional and non-functional requirements.

All planned test cases received a recorded status. Of these, 112 passed, two failed and six were blocked.

Although the quantitative execution and pass rate targets were achieved, unresolved high-severity defects prevent an unrestricted production release recommendation.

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

## 6. Test Deliverables

| Deliverable                      | File                   | Status    |
| -------------------------------- | ---------------------- | --------- |
| Test Plan                        | TEST_PLAN.md           | Completed |
| Test Cases                       | TEST_CASES.md          | Completed |
| Requirements Traceability Matrix | RTM.md                 | Completed |
| Test Execution Report            | TEST_EXECUTION.md      | Completed |
| Defect Reports                   | BUG_REPORTS.md         | Completed |
| Test Summary Report              | TEST_SUMMARY_REPORT.md | Completed |

## 7. Smoke Testing Results

| Metric              | Result |
| ------------------- | -----: |
| Planned Smoke Tests |     12 |
| Passed              |     12 |
| Failed              |      0 |
| Pass Rate           |   100% |

Smoke testing confirmed that the isolated QA environment was suitable for formal test execution.

Smoke test results are reported separately and are not included in the 120 formal test cases.

## 8. Formal Test Execution Results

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

## 9. Test Results by Module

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

## 10. Quality Metrics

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

## 11. Defect Summary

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

## 12. Failed and Blocked Test Cases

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

## 13. Significant Findings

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

## 15. Exit Criteria Evaluation

| Exit Criterion                      | Target       | Actual | Result  |
| ----------------------------------- | ------------ | ------ | ------- |
| Test Execution Rate                 | At least 95% | 95.00% | Met     |
| Test Pass Rate                      | At least 95% | 98.25% | Met     |
| Requirement Design Coverage         | 100%         | 100%   | Met     |
| Unresolved Critical or High Defects | 0            | 2 High | Not Met |

The quantitative test execution and pass rate targets were achieved.

However, the unresolved high-severity defects prevent unconditional release approval.

## 16. Residual Risks

| Risk                                                     | Assessment         |
| -------------------------------------------------------- | ------------------ |
| Unauthorized disclosure of order information             | High               |
| Unavailable password recovery functionality              | High               |
| Inability to remove or replace applied discounts         | Medium             |
| Production deployment configuration not fully validated  | Not assessed       |
| External provider availability and approval requirements | Partially assessed |
| Physical mobile device compatibility                     | Not assessed       |
| Comprehensive security vulnerabilities                   | Not assessed       |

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

## 18. Recommended Corrective Actions

1. Resolve BUG-PIZZA-003 by implementing appropriate order authorization and secure guest order tracking.
2. Perform confirmation testing and access control regression testing.
3. Resolve BUG-PIZZA-002 by restoring the required password recovery templates and validating the complete recovery workflow.
4. Execute the five blocked password recovery test cases.
5. Clarify discount code removal and replacement requirements.
6. Resolve BUG-PIZZA-001 according to the agreed business behavior.
7. Execute the blocked discount code test case.
8. Perform targeted regression testing of affected modules.
9. Update the defect reports, test execution results and release assessment.

## 19. Release Recommendation

**Recommendation: NO-GO for unrestricted production release.**

The application demonstrated successful functionality across most tested modules.

However, the unresolved unauthorized order access defect represents a significant security and customer privacy risk.

The unavailable password recovery workflow also prevents acceptance of an important account management requirement.

Corrective development, confirmation testing and targeted regression testing are required before reconsidering production release readiness.

The application may remain available for controlled local development and portfolio demonstration using fictional test data.

## 20. Test Closure Assessment

| Closure Activity                      | Status    |
| ------------------------------------- | --------- |
| Planned Test Cases Documented         | Completed |
| Requirements Traceability Established | Completed |
| Smoke Testing                         | Completed |
| Formal Test Case Status Recording     | Completed |
| Defect Documentation                  | Completed |
| Execution Record Reconciliation       | Completed |
| Duplicate Test Case Verification      | Completed |
| Quality Metrics Calculation           | Completed |
| Release Recommendation                | Completed |
| Defect Resolution                     | Pending   |
| Confirmation and Regression Testing   | Pending   |

Cycle 01 test execution and reporting activities are complete.

The application quality assessment remains subject to unresolved defects and the documented testing limitations.

## 21. Final Conclusion

The first formal QA cycle established a structured and traceable assessment of the Pizzashop application.

A total of 120 planned test cases were addressed, with 112 passed, two failed and six blocked.

The achieved execution rate was 95.00%, and the pass rate among executed tests was 98.25%.

Three defects were documented, including two high-severity issues requiring corrective action.

The test cycle provides a documented foundation for subsequent defect resolution, confirmation testing, regression testing and continuous quality improvement.

## 22. Report Approval

| Role           | Name          | Status         |
| -------------- | ------------- | -------------- |
| QA Responsible | Marian Nistor | Pending Review |
| Project Owner  | Marian Nistor | Pending Review |

**Final QA Recommendation:** NO-GO for unrestricted production release.
