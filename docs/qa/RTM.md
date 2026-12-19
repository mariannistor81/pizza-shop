# Requirements Traceability Matrix

## 1. Document Information

| Field                  | Details                                                                |
| ---------------------- | ---------------------------------------------------------------------- |
| Project                | Pizzashop                                                              |
| Document ID            | RTM-PIZZA-001                                                          |
| Version                | 1.0                                                                    |
| Author                 | Marian Nistor                                                          |
| Role                   | Software Tester / QA Engineer (Portfolio Project)                      |
| Created                | 2026-12-19                                                             |
| Status                 | Reviewed — Structural Validation and Cycle 01 Reconciliation Completed |
| Application Baseline   | 7f5bbda                                                                |
| Related Test Plan      | [TEST_PLAN.md](TEST_PLAN.md)                                           |
| Related Test Cases     | [TEST_CASES.md](TEST_CASES.md)                                         |
| Related Test Execution | [TEST_EXECUTION.md](TEST_EXECUTION.md)                                 |
| Related Test Summary   | [TEST_SUMMARY_REPORT.md](TEST_SUMMARY_REPORT.md)                       |

## 2. Purpose

This Requirements Traceability Matrix establishes the relationship
between documented Pizzashop requirements and designed test cases.

Its objectives are to:

- Verify that every documented requirement has associated test cases.
- Verify that every test case references valid requirements.
- Identify missing or invalid requirement mappings.
- Support risk-based testing and regression test selection.
- Provide traceability throughout the testing lifecycle.

## 3. Requirements Traceability Matrix

| Requirement ID | Requirement                       | Priority | Test Cases                                                                                                                                                                                                                                                                               | Test Count | Design Coverage |
| -------------- | --------------------------------- | -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- | --------------- |
| REQ-001        | Homepage and navigation           | Medium   | TC-HOME-001, TC-HOME-002, TC-HOME-003, TC-HOME-004, TC-HOME-005, TC-HOME-006                                                                                                                                                                                                             | 6          | Covered         |
| REQ-002        | Product catalog and categories    | High     | TC-CAT-001, TC-CAT-002, TC-CAT-003, TC-CAT-004, TC-CAT-005, TC-CAT-006, TC-ADM-002, TC-ADM-003, TC-ADM-004                                                                                                                                                                               | 9          | Covered         |
| REQ-003        | Product details and customization | High     | TC-CAT-004, TC-PROD-001, TC-PROD-002, TC-PROD-003, TC-PROD-004, TC-PROD-005, TC-PROD-006, TC-PROD-007                                                                                                                                                                                    | 8          | Covered         |
| REQ-004        | Shopping cart management          | Critical | TC-PROD-005, TC-CART-001, TC-CART-002, TC-CART-003, TC-CART-004, TC-CART-005, TC-CART-006, TC-CART-007, TC-DISC-005, TC-CHK-005, TC-COD-004                                                                                                                                              | 11         | Covered         |
| REQ-005        | Discount codes                    | High     | TC-DISC-001, TC-DISC-002, TC-DISC-003, TC-DISC-004, TC-DISC-005, TC-CHK-005, TC-ADM-005                                                                                                                                                                                                  | 7          | Covered         |
| REQ-006        | Checkout and customer information | Critical | TC-CART-006, TC-CHK-001, TC-CHK-002, TC-CHK-003, TC-CHK-004, TC-CHK-005, TC-CHK-006, TC-COD-002, TC-COD-003, TC-PAY-002, TC-PAY-005, TC-ORD-002                                                                                                                                          | 12         | Covered         |
| REQ-007        | Cash on delivery                  | Critical | TC-COD-001, TC-COD-002, TC-COD-003, TC-COD-004, TC-ORD-001, TC-ACR-003                                                                                                                                                                                                                   | 6          | Covered         |
| REQ-008        | Stripe payment integration        | Critical | TC-PAY-001, TC-PAY-002, TC-PAY-003, TC-PAY-004, TC-PAY-005, TC-PAY-006                                                                                                                                                                                                                   | 6          | Covered         |
| REQ-009        | User registration                 | High     | TC-REG-001, TC-REG-002, TC-REG-003, TC-REG-004, TC-REG-005, TC-REG-006                                                                                                                                                                                                                   | 6          | Covered         |
| REQ-010        | Traditional login and logout      | High     | TC-AUTH-001, TC-AUTH-002, TC-AUTH-003, TC-AUTH-004, TC-AUTH-005, TC-AUTH-006, TC-PWD-003, TC-SEC-006                                                                                                                                                                                     | 8          | Covered         |
| REQ-011        | Google authentication             | High     | TC-GOOG-001, TC-GOOG-002, TC-GOOG-003, TC-GOOG-004                                                                                                                                                                                                                                       | 4          | Covered         |
| REQ-012        | Facebook authentication           | High     | TC-FB-001, TC-FB-002, TC-FB-003, TC-FB-004                                                                                                                                                                                                                                               | 4          | Covered         |
| REQ-013        | Password recovery                 | High     | TC-PWD-001, TC-PWD-002, TC-PWD-003, TC-PWD-004, TC-PWD-005, TC-PWD-006                                                                                                                                                                                                                   | 6          | Covered         |
| REQ-014        | Favorites management              | Medium   | TC-FAV-001, TC-FAV-002, TC-FAV-003, TC-FAV-004, TC-FAV-005, TC-FAV-006                                                                                                                                                                                                                   | 6          | Covered         |
| REQ-015        | Order tracking                    | High     | TC-COD-002, TC-ORD-001, TC-ORD-002, TC-ORD-003, TC-ORD-004, TC-ORD-005, TC-STS-002, TC-STS-003                                                                                                                                                                                           | 8          | Covered         |
| REQ-016        | Order status management           | High     | TC-ORD-003, TC-STS-001, TC-STS-002, TC-STS-003, TC-STS-004, TC-STS-005, TC-EMAIL-001, TC-EMAIL-005                                                                                                                                                                                       | 8          | Covered         |
| REQ-017        | Email notifications               | High     | TC-PWD-001, TC-EMAIL-001, TC-EMAIL-002, TC-EMAIL-003, TC-EMAIL-004, TC-EMAIL-005, TC-ACR-002                                                                                                                                                                                             | 7          | Covered         |
| REQ-018        | Abandoned cart reminders          | Medium   | TC-ACR-001, TC-ACR-002, TC-ACR-003, TC-ACR-004, TC-ACR-005                                                                                                                                                                                                                               | 5          | Covered         |
| REQ-019        | Contact form                      | Medium   | TC-CON-001, TC-CON-002, TC-CON-003, TC-CON-004                                                                                                                                                                                                                                           | 4          | Covered         |
| REQ-020        | Administration dashboard          | High     | TC-ADM-001, TC-ADM-002, TC-ADM-003, TC-ADM-004, TC-ADM-005, TC-ADM-006                                                                                                                                                                                                                   | 6          | Covered         |
| REQ-021        | Responsive design                 | Medium   | TC-HOME-005, TC-CHK-006, TC-UI-001, TC-UI-002, TC-UI-003, TC-UI-004, TC-UI-005                                                                                                                                                                                                           | 7          | Covered         |
| REQ-022        | Basic security and access control | Critical | TC-PROD-007, TC-REG-005, TC-AUTH-002, TC-AUTH-003, TC-AUTH-006, TC-GOOG-004, TC-FB-004, TC-PWD-002, TC-PWD-004, TC-PWD-005, TC-FAV-005, TC-FAV-006, TC-ORD-004, TC-ORD-005, TC-STS-005, TC-EMAIL-002, TC-ADM-006, TC-SEC-001, TC-SEC-002, TC-SEC-003, TC-SEC-004, TC-SEC-005, TC-SEC-006 | 23         | Covered         |

## 4. Coverage Summary

| Metric                                 | Value |
| -------------------------------------- | ----- |
| Total requirements                     | 22    |
| Unique designed test cases             | 120   |
| Mapped test cases                      | 120   |
| Total requirement-to-test associations | 167   |
| Covered requirements                   | 22    |
| Uncovered requirements                 | 0     |
| Unmapped test cases                    | 0     |
| Unknown requirement IDs                | 0     |
| Empty requirement mappings             | 0     |
| Requirements design coverage           | 100%  |
| Formally executed test cases           | 0     |

## 5. Coverage Calculation

Requirements design coverage is calculated as:

Coverage = (Covered Requirements / Total Requirements) x 100

Calculation:

(22 / 22) x 100 = 100%

A requirement is considered covered when at least one designed
test case references its identifier.

A test case may reference multiple requirements. Therefore,
the total number of requirement-to-test associations may
exceed the number of unique test cases.

## 6. Traceability Validation

| Validation Check                                  | Result                   |
| ------------------------------------------------- | ------------------------ |
| All documented requirements have associated tests | Pass                     |
| All designed test cases have requirement mappings | Pass                     |
| No unknown requirement identifiers                | Pass                     |
| No empty requirement mappings                     | Pass                     |
| No duplicate test case identifiers                | Pass                     |
| Semantic review of requirement mappings           | Initial Review Completed |
| Formal test execution                             | Completed — Cycle 01     |

The traceability matrix was generated programmatically using
PowerShell by extracting requirement identifiers from the
test plan and requirement mappings from the test case document.
Following formal test execution, all 120 designed test cases
were reconciled against their recorded execution results.

The reconciliation confirmed:

- 120 planned test cases.
- 120 unique execution records.
- 112 passed test cases.
- 2 failed test cases.
- 6 blocked test cases.
- No missing, unexpected or duplicate test case identifiers.

Requirements design coverage remains 100%.

Detailed execution results are available in
[TEST_EXECUTION.md](TEST_EXECUTION.md).

The consolidated quality assessment is available in
[TEST_SUMMARY_REPORT.md](TEST_SUMMARY_REPORT.md).

## 7. Limitations

The reported coverage represents requirements-to-test-case
design traceability.

It does not demonstrate:

- Successful execution of all designed test cases.
- Complete functional or security coverage.
- Complete source code or branch coverage.
- Absence of application defects.
- Production readiness.

The initial semantic review confirmed the relevance of the
primary requirement-to-test mappings based on test case titles.

Formal test execution provided additional verification of
application behavior within the documented testing scope.

However, comprehensive semantic validation of all secondary
requirement mappings was not independently performed.

The 100% requirements design coverage does not represent
a test pass rate or guarantee complete functional coverage.

Failed and blocked test cases are documented in
[TEST_EXECUTION.md](TEST_EXECUTION.md).

Unresolved defects are documented in
[BUG_REPORTS.md](BUG_REPORTS.md).

## 8. Maintenance

Update this matrix whenever:

- A requirement is added, modified, or removed.
- A test case is added, modified, or removed.
- Requirement-to-test-case mappings change.
- The agreed testing scope changes.

Recalculate coverage metrics after every relevant change.

## 9. Review and Approval

| Role           | Name          | Status           |
| -------------- | ------------- | ---------------- |
| Project Owner  | Marian Nistor | Pending Approval |
| QA Responsible | Marian Nistor | Pending Approval |

Structural traceability validation has been completed.

Formal test execution records have been reconciled against
all 120 designed test cases.

All 22 documented requirements remain associated with
at least one designed test case.

Final approval remains subject to manual review of the
requirement-to-test-case relationships.

Traceability validation does not constitute production
release approval.
