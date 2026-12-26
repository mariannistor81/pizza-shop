# Requirements Traceability Matrix

## 1. Document Information

| Field                  | Details                                           |
| :--------------------- | :------------------------------------------------ |
| Project                | Pizzashop                                         |
| Document ID            | RTM-PIZZA-001                                     |
| Version | 1.7 |
| Author                 | Marian Nistor                                     |
| Role                   | Software Tester / QA Engineer (Portfolio Project) |
| Created                | 2026-12-19                                        |
| Last Updated | 2026-12-26 |
| Status | Final QA reconciliation approved for Local QA — documentation integration pending |
| Test Cycle | Cycle 01 + Post-Cycle Retesting + Final QA (Local QA approval recorded) |
| Application Baseline   | 7f5bbda                                           |
| Correction Branch      | `fix/BUG-PIZZA-001`                                 |
| Related Test Plan      | [TEST_PLAN.md](TEST_PLAN.md)                      |
| Related Test Cases     | [TEST_CASES.md](TEST_CASES.md)                    |
| Related Test Execution | [TEST_EXECUTION.md](TEST_EXECUTION.md)            |
| Related Defect Reports | [BUG_REPORTS.md](BUG_REPORTS.md)                  |
| Related Test Summary   | [TEST_SUMMARY_REPORT.md](TEST_SUMMARY_REPORT.md)  |

### Revision History

| Version | Date       | Author        | Description                                                                                                                                                                                                                |
| :------ | :--------- | :------------ | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1.0     | 2026-12-19 | Marian Nistor | Initial requirements traceability matrix covering 22 requirements and 120 designed test cases, including Cycle 01 execution reconciliation.                                                                                |
| 1.1     | 2026-12-21 | Marian Nistor | Expanded traceability to include five additional regression test cases related to BUG-PIZZA-003, corrected formal execution metrics and added post-cycle retest traceability while preserving historical Cycle 01 results. |
| 1.2     | 2026-12-21 | Marian Nistor | Updated BUG-PIZZA-003 integration status and post-integration verification results while preserving requirements traceability.                                                                                             |
| 1.3     | 2026-12-23 | Marian Nistor | Added BUG-PIZZA-002 formal retest, supplementary and automated traceability, evidence reconciliation and updated defect status; corrected DOC-OBS-001 while preserving formal mappings and historical execution metrics.   |
| 1.4 | 2026-12-24 | Marian Nistor | Recorded BUG-PIZZA-002 integration, post-integration regression and closure; preserved historical formal results. |
| 1.5 | 2026-12-24 | Marian Nistor | Recorded BUG-PIZZA-001 local corrective verification, evidence and pending integration. |
| 1.6 | 2026-12-24 | Marian Nistor | Recorded BUG-PIZZA-001 integration, post-integration regression and closure disposition; preserved historical formal results. |
| 1.7 | 2026-12-26 | QA review | Recorded owner-approved Local QA reconciliation and release decision, scope limitations and preserved historical results. |

**Current revision notice:** Owner-approved Final QA reconciliation for application baseline `5b47099bf48be57b872f841ab6020a4f4d389748` (main). Refer to the final QA section for approved Local QA dispositions, evidence limitations and release decision. Earlier baseline, defect, status and metric statements remain historical where superseded. Documentation-only pull request review and integration remain pending.

## 2. Purpose

This Requirements Traceability Matrix establishes the relationship between documented Pizzashop requirements, designed test cases, formal execution results, reported defects and subsequent retesting activities.

Its objectives are to:

- Verify that every documented requirement has associated test cases.
- Verify that every test case references valid requirements.
- Identify missing or invalid requirement mappings.
- Support risk-based testing and regression test selection.
- Provide traceability throughout the testing lifecycle.
- Establish traceability between reported defects and affected requirements.
- Associate corrective verification activities with relevant formal test cases.
- Preserve historical execution results while documenting subsequent defect resolution.
- Support coverage analysis and release readiness assessment.

### Traceability Scope

The traceability matrix distinguishes between the following testing stages:

| Testing Stage             | Scope                                                                           |
| :------------------------ | :------------------------------------------------------------------------------ |
| Initial Test Design       | 22 requirements and 120 designed formal test cases                              |
| Cycle 01 Formal Execution | 120 recorded test case outcomes                                                 |
| Post-Cycle Retesting      | Confirmation testing and regression testing for BUG-PIZZA-003 and BUG-PIZZA-002 |
| Expanded Test Design      | 22 requirements and 125 designed formal test cases                              |

The five additional regression test cases were introduced to strengthen order authorization, guest session access control and payment endpoint authorization coverage.

The expanded test catalog does not modify the original Cycle 01 execution results.

Requirements design coverage, formal execution coverage, automated verification results and defect resolution progress are treated as separate measurements.

A requirement being covered by designed test cases does not necessarily indicate that all associated test cases have been executed or passed.

## 3. Requirements Traceability Matrix

| Requirement ID | Requirement                       | Priority | Test Cases                                                                                                                                                                                                                                                                                                                                           | Test Count | Design Coverage |
| -------------- | --------------------------------- | -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------: | --------------- |
| REQ-001        | Homepage and navigation           | Medium   | TC-HOME-001, TC-HOME-002, TC-HOME-003, TC-HOME-004, TC-HOME-005, TC-HOME-006                                                                                                                                                                                                                                                                         |          6 | Covered         |
| REQ-002        | Product catalog and categories    | High     | TC-CAT-001, TC-CAT-002, TC-CAT-003, TC-CAT-004, TC-CAT-005, TC-CAT-006, TC-ADM-002, TC-ADM-003, TC-ADM-004                                                                                                                                                                                                                                           |          9 | Covered         |
| REQ-003        | Product details and customization | High     | TC-CAT-004, TC-PROD-001, TC-PROD-002, TC-PROD-003, TC-PROD-004, TC-PROD-005, TC-PROD-006, TC-PROD-007                                                                                                                                                                                                                                                |          8 | Covered         |
| REQ-004        | Shopping cart management          | Critical | TC-PROD-005, TC-CART-001, TC-CART-002, TC-CART-003, TC-CART-004, TC-CART-005, TC-CART-006, TC-CART-007, TC-DISC-005, TC-CHK-005, TC-COD-004                                                                                                                                                                                                          |         11 | Covered         |
| REQ-005        | Discount codes                    | High     | TC-DISC-001, TC-DISC-002, TC-DISC-003, TC-DISC-004, TC-DISC-005, TC-CHK-005, TC-ADM-005                                                                                                                                                                                                                                                              |          7 | Covered         |
| REQ-006        | Checkout and customer information | Critical | TC-CART-006, TC-CHK-001, TC-CHK-002, TC-CHK-003, TC-CHK-004, TC-CHK-005, TC-CHK-006, TC-COD-002, TC-COD-003, TC-PAY-002, TC-PAY-005, TC-ORD-002                                                                                                                                                                                                      |         12 | Covered         |
| REQ-007        | Cash on delivery                  | Critical | TC-COD-001, TC-COD-002, TC-COD-003, TC-COD-004, TC-ORD-001, TC-ACR-003                                                                                                                                                                                                                                                                               |          6 | Covered         |
| REQ-008        | Stripe payment integration        | Critical | TC-PAY-001, TC-PAY-002, TC-PAY-003, TC-PAY-004, TC-PAY-005, TC-PAY-006, TC-PAY-007, TC-PAY-008                                                                                                                                                                                                                                                       |          8 | Covered         |
| REQ-009        | User registration                 | High     | TC-REG-001, TC-REG-002, TC-REG-003, TC-REG-004, TC-REG-005, TC-REG-006                                                                                                                                                                                                                                                                               |          6 | Covered         |
| REQ-010        | Traditional login and logout      | High     | TC-AUTH-001, TC-AUTH-002, TC-AUTH-003, TC-AUTH-004, TC-AUTH-005, TC-AUTH-006, TC-PWD-003, TC-SEC-006                                                                                                                                                                                                                                                 |          8 | Covered         |
| REQ-011        | Google authentication             | High     | TC-GOOG-001, TC-GOOG-002, TC-GOOG-003, TC-GOOG-004                                                                                                                                                                                                                                                                                                   |          4 | Covered         |
| REQ-012        | Facebook authentication           | High     | TC-FB-001, TC-FB-002, TC-FB-003, TC-FB-004                                                                                                                                                                                                                                                                                                           |          4 | Covered         |
| REQ-013        | Password recovery                 | High     | TC-PWD-001, TC-PWD-002, TC-PWD-003, TC-PWD-004, TC-PWD-005, TC-PWD-006                                                                                                                                                                                                                                                                               |          6 | Covered         |
| REQ-014        | Favorites management              | Medium   | TC-FAV-001, TC-FAV-002, TC-FAV-003, TC-FAV-004, TC-FAV-005, TC-FAV-006                                                                                                                                                                                                                                                                               |          6 | Covered         |
| REQ-015        | Order tracking                    | High     | TC-COD-002, TC-ORD-001, TC-ORD-002, TC-ORD-003, TC-ORD-004, TC-ORD-005, TC-STS-002, TC-STS-003, TC-ORD-006, TC-ORD-007, TC-ORD-008, TC-PAY-007, TC-PAY-008                                                                                                                                                                                           |         13 | Covered         |
| REQ-016        | Order status management           | High     | TC-ORD-003, TC-STS-001, TC-STS-002, TC-STS-003, TC-STS-004, TC-STS-005, TC-EMAIL-001, TC-EMAIL-005                                                                                                                                                                                                                                                   |          8 | Covered         |
| REQ-017        | Email notifications               | High     | TC-PWD-001, TC-EMAIL-001, TC-EMAIL-002, TC-EMAIL-003, TC-EMAIL-004, TC-EMAIL-005, TC-ACR-002                                                                                                                                                                                                                                                         |          7 | Covered         |
| REQ-018        | Abandoned cart reminders          | Medium   | TC-ACR-001, TC-ACR-002, TC-ACR-003, TC-ACR-004, TC-ACR-005                                                                                                                                                                                                                                                                                           |          5 | Covered         |
| REQ-019        | Contact form                      | Medium   | TC-CON-001, TC-CON-002, TC-CON-003, TC-CON-004                                                                                                                                                                                                                                                                                                       |          4 | Covered         |
| REQ-020        | Administration dashboard          | High     | TC-ADM-001, TC-ADM-002, TC-ADM-003, TC-ADM-004, TC-ADM-005, TC-ADM-006                                                                                                                                                                                                                                                                               |          6 | Covered         |
| REQ-021        | Responsive design                 | Medium   | TC-HOME-005, TC-CHK-006, TC-UI-001, TC-UI-002, TC-UI-003, TC-UI-004, TC-UI-005                                                                                                                                                                                                                                                                       |          7 | Covered         |
| REQ-022        | Basic security and access control | Critical | TC-PROD-007, TC-REG-005, TC-AUTH-002, TC-AUTH-003, TC-AUTH-006, TC-GOOG-004, TC-FB-004, TC-PWD-002, TC-PWD-004, TC-PWD-005, TC-FAV-005, TC-FAV-006, TC-ORD-004, TC-ORD-005, TC-STS-005, TC-EMAIL-002, TC-ADM-006, TC-SEC-001, TC-SEC-002, TC-SEC-003, TC-SEC-004, TC-SEC-005, TC-SEC-006, TC-ORD-006, TC-ORD-007, TC-ORD-008, TC-PAY-007, TC-PAY-008 |         28 | Covered         |

## 4. Coverage Summary

### Requirements Design Coverage

| Metric                                 | Cycle 01 | Expanded Test Catalog |
| -------------------------------------- | -------: | --------------------: |
| Total requirements                     |       22 |                    22 |
| Unique designed test cases             |      120 |                   125 |
| Mapped test cases                      |      120 |                   125 |
| Total requirement-to-test associations |      167 |                   179 |
| Covered requirements                   |       22 |                    22 |
| Uncovered requirements                 |        0 |                     0 |
| Unmapped test cases                    |        0 |                     0 |
| Unknown requirement IDs                |        0 |                     0 |
| Empty requirement mappings             |        0 |                     0 |
| Requirements design coverage           |  100.00% |               100.00% |

The five additional regression cases introduce 12 associations. Structural validation and exact mapping reconciliation against the current repository files passed on 2026-12-21.

### Formal Test Execution Coverage

| Metric                              | Cycle 01 | Expanded Test Catalog |
| ----------------------------------- | -------: | --------------------: |
| Designed test cases                 |      120 |                   125 |
| Formally executed test cases        |      114 |                   114 |
| Passed                              |      112 |                   112 |
| Failed                              |        2 |                     2 |
| Blocked                             |        6 |                     6 |
| Not Run                             |        0 |                     5 |
| Not Applicable                      |        0 |                     0 |
| Formal execution rate               |   95.00% |                91.20% |
| Pass rate among executed test cases |   98.25% |                98.25% |

The expanded catalog column carries forward historical results; it is not a new execution cycle or a measurement of the corrected build. The five additional formal procedures remain Not Run. The lower execution rate reflects the larger catalog.

### Post-Cycle Retesting Summary — BUG-PIZZA-003

| Verification Area                           | Total | Passed | Failed |
| ------------------------------------------- | ----: | -----: | -----: |
| Unique automated tests                      |    11 |     11 |      0 |
| Manual retest scenarios                     |     9 |      9 |      0 |
| Stripe integration verification checkpoints |    12 |     12 |      0 |

The Stripe checkpoints are part of MT-008, not additional independent tests. Retest results remain separate from historical formal execution metrics. See [TEST_EXECUTION.md](TEST_EXECUTION.md).

### Post-Cycle Retesting Summary — BUG-PIZZA-002

| Verification Area                                       | Total | Passed |
| ------------------------------------------------------- | ----: | -----: |
| Formal local retests (including two adapted procedures) |     6 |      6 |
| Supplementary scenarios                                 |     5 |      5 |
| Supplementary checkpoints                               |    40 |     40 |
| Additional CSRF technical checks                        |   126 |    126 |
| Distinct password recovery automated tests              |    15 |     15 |
| Distinct order authorization regression tests           |    11 |     11 |
| Automated individual executions across four runs        |    82 |     82 |

These results are separate from historical formal execution coverage. See Section 11 and [TEST_EXECUTION.md](TEST_EXECUTION.md).

## 5. Coverage Calculation

- Requirements design coverage = (Covered requirements / Total requirements) x 100 = (22 / 22) x 100 = 100.00%.
- Cycle 01 formal execution rate = (114 / 120) x 100 = 95.00%.
- Expanded catalog formal execution rate = (114 / 125) x 100 = 91.20%.
- Historical pass rate = (112 / 114) x 100 = 98.25%.

A requirement is covered at design level when at least one designed test case references it. A test case may reference multiple requirements; each distinct requirement-to-test pair is counted once. The expanded matrix contains 179 associations across 125 unique test cases. Executed tests comprise Pass and Fail outcomes only. Design coverage is not execution coverage, code coverage or a pass rate.

## 6. Traceability Validation

| Validation Check                                              | Result                                              |
| ------------------------------------------------------------- | --------------------------------------------------- |
| Original Cycle 01 reconciliation                              | Completed                                           |
| Expanded matrix internal requirement count                    | Pass — 22                                           |
| Expanded matrix internal unique test count                    | Pass — 125                                          |
| Expanded matrix internal association count                    | Pass — 179                                          |
| Expanded matrix row counts and duplicate associations         | Pass                                                |
| Reconciliation against current TEST_PLAN.md and TEST_CASES.md | Pass                                                |
| Semantic review of original mappings                          | Initial Review Completed                            |
| Comprehensive semantic review                                 | Pending                                             |
| Formal test execution                                         | Completed — Cycle 01; five additional cases Not Run |

The original matrix was generated programmatically using PowerShell. Cycle 01 reconciliation confirmed 120 unique execution records: 112 Pass, 2 Fail and 6 Blocked, with no missing, unexpected or duplicate identifiers. These historical results are preserved.

The expanded matrix retains the original associations and adds the five regression cases. Structural validation and exact mapping reconciliation against the current repository files passed on 2026-12-21. All 179 associations matched, with no missing, unexpected or duplicate associations. Comprehensive semantic review remains pending.

DOC-OBS-001: The inconsistent comprehensive semantic review status has been corrected to Pending. Structural validation does not establish semantic completeness. Validation of the updated revision and consolidated documentation remains pending.

Detailed results are available in [TEST_EXECUTION.md](TEST_EXECUTION.md). The consolidated quality assessment is maintained in [TEST_SUMMARY_REPORT.md](TEST_SUMMARY_REPORT.md).

## 7. Limitations

The reported coverage represents requirements-to-test-case design traceability.

It does not demonstrate:

- Successful execution of all designed test cases.
- Complete functional or security coverage.
- Complete source code or branch coverage.
- Absence of application defects.
- Production readiness.

The initial semantic review confirmed the relevance of the primary requirement-to-test mappings based on test case titles.

Formal test execution provided additional verification of application behavior within the documented testing scope.

However, comprehensive semantic validation of all secondary requirement mappings was not independently performed.

The 100% requirements design coverage does not represent a test pass rate or guarantee complete functional coverage.

Password recovery verification was performed in local QA; real SMTP delivery, comprehensive security and timing-side-channel testing, code coverage, production validation and new Stripe Sandbox execution were not established. Integration and post-integration verification completed on 2026-12-24.

Failed and blocked test cases are documented in [TEST_EXECUTION.md](TEST_EXECUTION.md).

Unresolved defects are documented in [BUG_REPORTS.md](BUG_REPORTS.md).

## 8. Maintenance

Update this matrix whenever:

- A requirement is added, modified, or removed.
- A test case is added, modified, or removed.
- Requirement-to-test-case mappings change.
- The agreed testing scope changes.

Recalculate coverage metrics after every relevant change. Update defect and retest traceability after corrective verification, preserving historical execution records.

## 9. Review and Approval

| Role           | Name          | Status           |
| :------------- | :------------ | :--------------- |
| Project Owner  | Marian Nistor | Pending Approval |
| QA Responsible | Marian Nistor | Pending Approval |

Historical and expanded structural traceability validation have been completed. Exact mapping reconciliation against the current repository files passed on 2026-12-21.

Cycle 01 formal execution records have been reconciled against the original 120 designed test cases. The expanded catalog contains 125 cases.

All 22 documented requirements remain associated with at least one designed test case.

Final approval remains subject to manual review of the requirement-to-test-case relationships and consolidated validation of the updated QA documents.

Traceability validation does not constitute production release approval.

## 10. Post-Cycle Retest Traceability — BUG-PIZZA-003

- **Retest ID:** RT-PIZZA-003-001
- **Retest Date:** 2026-12-21
- **Correction Branch:** `fix/BUG-PIZZA-003`
- **Defect Status:** Closed within verified QA scope; integrated into main and post-integration automated verification passed.

| Requirement | Additional Test Cases                                      | Verification Scope                   |
| ----------- | ---------------------------------------------------------- | ------------------------------------ |
| REQ-008     | TC-PAY-007, TC-PAY-008                                     | Payment endpoint authorization       |
| REQ-015     | TC-ORD-006, TC-ORD-007, TC-ORD-008, TC-PAY-007, TC-PAY-008 | Order tracking and authorized access |
| REQ-022     | TC-ORD-006, TC-ORD-007, TC-ORD-008, TC-PAY-007, TC-PAY-008 | Security and access control          |

| Formal Test Case | Automated Evidence                 | Manual Evidence        | Retest Assessment          | Formal Status     |
| ---------------- | ---------------------------------- | ---------------------- | -------------------------- | ----------------- |
| TC-ORD-005       | AT-ORD-001, AT-ORD-002, AT-ORD-003 | MT-001, MT-002, MT-003 | Defect confirmation passed | Fail (historical) |
| TC-ORD-006       | AT-ORD-003                         | MT-003                 | Equivalent scenario passed | Not Run           |
| TC-ORD-007       | AT-ORD-005, AT-ORD-011             | MT-004                 | Equivalent scenario passed | Not Run           |
| TC-ORD-008       | AT-ORD-006, AT-ORD-011             | MT-005                 | Equivalent scenario passed | Not Run           |
| TC-PAY-007       | AT-ORD-007                         | MT-006, MT-008         | Partial formal coverage    | Not Run           |
| TC-PAY-008       | AT-ORD-008                         | MT-007, MT-009         | Partial formal coverage    | Not Run           |

The original TC-ORD-005 failure is preserved. Confirmation testing passed separately. The five new cases require separately recorded formal execution. Payment authorization checks did not cover all paid/unpaid order and authenticated/anonymous combinations; unauthorized confirmation requests did not include Stripe session identifiers. Guest online payment was not manually retested.

| Defect        | Affected Requirements                                    | Original Test Case | Current Status                      |
| ------------- | -------------------------------------------------------- | ------------------ | ----------------------------------- |
| BUG-PIZZA-001 | REQ-005                                                  | TC-DISC-005        | New                                 |
| BUG-PIZZA-002 | REQ-013; related verification: REQ-010, REQ-017, REQ-022 | TC-PWD-001         | Closed |
| BUG-PIZZA-003 | REQ-015, REQ-022; related regression: REQ-008            | TC-ORD-005         | Closed (integrated; QA verified)    |

Defect closure rate: 2 / 3 = 66.67%. Verified corrective progress: 2 / 3 = 66.67%. Release remains NO-GO: expanded formal execution coverage (91.20%) is below 95.00%. BUG-PIZZA-003 and BUG-PIZZA-002 are integrated and verified within QA scope.

See [BUG_REPORTS.md](BUG_REPORTS.md) and [TEST_EXECUTION.md](TEST_EXECUTION.md) for detailed evidence and limitations.

## 11. Post-Cycle Retest Traceability — BUG-PIZZA-002

- **Retest ID:** RT-PIZZA-002-001
- **Retest Date:** 2026-12-23
- **Correction Branch:** `fix/BUG-PIZZA-002`
- **Defect Status at local retest:** Retest Passed – Pending Integration

### 11.1. Formal Retest Traceability

| Formal Test Case | Requirements     | Cycle 01 | Local Retest   | Automated References   | Evidence               |
| ---------------- | ---------------- | -------- | -------------- | ---------------------- | ---------------------- |
| TC-PWD-001       | REQ-013, REQ-017 | Fail     | Pass (adapted) | AT-PWD-001, AT-PWD-002 | EV-002-002, EV-002-003 |
| TC-PWD-002       | REQ-013, REQ-022 | Blocked  | Pass (adapted) | AT-PWD-003             | EV-002-003             |
| TC-PWD-003       | REQ-013, REQ-010 | Blocked  | Pass           | AT-PWD-004             | EV-002-004             |
| TC-PWD-004       | REQ-013, REQ-022 | Blocked  | Pass           | AT-PWD-005             | EV-002-005             |
| TC-PWD-005       | REQ-013, REQ-022 | Blocked  | Pass           | AT-PWD-006             | EV-002-006             |
| TC-PWD-006       | REQ-013          | Blocked  | Pass           | AT-PWD-007             | EV-002-007             |

Six local retests passed; TC-PWD-001 and TC-PWD-002 used file-based email verification instead of real SMTP delivery. The 11 formal associations already exist in Section 3 and are not counted again. Historical outcomes remain unchanged.

### 11.2. Supplementary Scenario Traceability

| Scenario   | Scope                          | Requirements     | Checkpoints | Result | Automated References                           | Evidence                |
| ---------- | ------------------------------ | ---------------- | ----------: | ------ | ---------------------------------------------- | ----------------------- |
| ST-PWD-001 | Empty email rejection          | REQ-013          |         7/7 | Pass   | AT-PWD-008                                     | No dedicated screenshot |
| ST-PWD-002 | Invalid email format rejection | REQ-013          |         7/7 | Pass   | AT-PWD-009                                     | No dedicated screenshot |
| ST-PWD-003 | Weak password rejection        | REQ-013, REQ-022 |       11/11 | Pass   | AT-PWD-010                                     | EV-002-008              |
| ST-PWD-004 | Expired token rejection        | REQ-013, REQ-022 |         8/8 | Pass   | AT-PWD-011                                     | EV-002-009              |
| ST-PWD-005 | CSRF protection                | REQ-013, REQ-022 |         7/7 | Pass   | AT-PWD-012, AT-PWD-013, AT-PWD-014, AT-PWD-015 | EV-002-010              |

Five scenarios, eight supplementary requirement associations and 40/40 checkpoints passed. EV-002-011 and EV-002-012 provide automated evidence for the supplementary scope. The additional 126/126 CSRF technical checks extend ST-PWD-005; they are not distinct formal cases.

### 11.3. Automated Password Recovery Traceability

| Automated ID | Scope                              | Requirements     | Result |
| ------------ | ---------------------------------- | ---------------- | ------ |
| AT-PWD-001   | Recovery form accessibility        | REQ-013          | Pass   |
| AT-PWD-002   | Registered email reset request     | REQ-013, REQ-017 | Pass   |
| AT-PWD-003   | Unknown email reset request        | REQ-013, REQ-022 | Pass   |
| AT-PWD-004   | Successful password reset          | REQ-013, REQ-010 | Pass   |
| AT-PWD-005   | Invalid reset token rejection      | REQ-013, REQ-022 | Pass   |
| AT-PWD-006   | Previously used token rejection    | REQ-013, REQ-022 | Pass   |
| AT-PWD-007   | Mismatched password rejection      | REQ-013          | Pass   |
| AT-PWD-008   | Empty email rejection              | REQ-013          | Pass   |
| AT-PWD-009   | Invalid email format rejection     | REQ-013          | Pass   |
| AT-PWD-010   | Weak password rejection            | REQ-013, REQ-022 | Pass   |
| AT-PWD-011   | Expired reset token rejection      | REQ-013, REQ-022 | Pass   |
| AT-PWD-012   | Recovery missing CSRF token        | REQ-013, REQ-022 | Pass   |
| AT-PWD-013   | Recovery mismatched CSRF token     | REQ-013, REQ-022 | Pass   |
| AT-PWD-014   | Confirmation missing CSRF token    | REQ-013, REQ-022 | Pass   |
| AT-PWD-015   | Confirmation mismatched CSRF token | REQ-013, REQ-022 | Pass   |

The 15 password recovery automated tests have 26 requirement associations: REQ-013 (15), REQ-022 (9), REQ-010 (1), REQ-017 (1). These associations are separate from formal and supplementary mappings. See [TEST_CASES.md](TEST_CASES.md) for method references and [TEST_EXECUTION.md](TEST_EXECUTION.md) for execution results.

### 11.4. Order Authorization Regression Traceability

The existing AT-ORD-001–011 references remain applicable to the order authorization regression scope (REQ-008, REQ-015 and REQ-022). The full local suite passed all 26 distinct tests (15 password recovery and 11 order authorization). Four runs recorded 82/82 individual executions in 61.466 seconds. Stripe interactions were mocked; no new Stripe Sandbox run was performed. TC-ORD-006–008 and TC-PAY-007–008 remain formally Not Run.

### 11.5. Evidence and Coverage Reconciliation

The evidence register in [TEST_EXECUTION.md](TEST_EXECUTION.md) contains 12 references, of which 11 are available and previously verified (8 PNG and 3 Markdown files; 656995 bytes). EV-002-001, the original defect screenshot, is unavailable. EV-002-010 documents additional CSRF checks; EV-002-011 and EV-002-012 document targeted and full regression. Evidence availability is 91.67%; available-file verification is 11/11. Screenshots do not independently establish every procedural checkpoint.

Formal design coverage remains 22 requirements, 125 unique formal cases and 179 associations (100% requirements design coverage). The eight supplementary and 26 password recovery automated associations remain separate. Historical execution and pass rates are unchanged. Integration and post-integration verification completed; comprehensive semantic review and final approval remain pending. Release remains NO-GO.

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

TRACE-OBS-001: the historical BUG-PIZZA-001 association with TC-DISC-005 is contextual; that formal case tests repeated application, not explicit removal. EXP-DISC-001 and ST-DISC-001 provide removal confirmation; ST-DISC-004 and AT-DISC-003 support repeated-application regression. ST-DISC-004 used QADISC20 rather than the formal QA10 fixture; no exact formal TC-DISC-005 rerun is claimed. Formal case definitions and historical outcomes are retained.

### Approved acceptance criteria and corrective traceability

| ID | Criterion | AT-DISC suffixes | ST-DISC suffixes | Result |
| --- | --- | --- | --- | --- |
| AC-001 | Explicit removal | 004, 005, 017 | 001 | PASS |
| AC-002 | Valid replacement | 006, 017 | 002 | PASS |
| AC-003 | Invalid replacement preserves valid code | 007–010, 024 | 003 | PASS |
| AC-004 | Immediate recalculation | 002, 004, 006, 018–020 | 001, 002, 005, 006, 009 | PASS |
| AC-005 | Empty cart reset | 011, 012, 014 | 007 | PASS |
| AC-006 | Partial removal preserves discount | 013 | 005 | PASS |
| AC-007 | Session isolation | 015 | 008 | PASS |
| AC-008 | POST and CSRF protection | 016, 021–024 | Not required | PASS |

### Supplementary manual scenarios

Preconditions: isolated QA, valid QADISC10 (10%), QADISC20 (20%), QAFIX80 (80 RON); INVALIDQA999 verified absent. Use independent sessions for isolation and fictitious data for cash checkout.

| ID | Scenario | Procedure and expected result | AT-DISC suffixes | Screenshot references | Reported result |
| --- | --- | --- | --- | --- | --- |
| ST-DISC-001 | Explicit removal | Apply 10%; remove code; retain items and restore subtotal. | 001, 004, 005, 017 | EV-002, EV-003 | PASS |
| ST-DISC-002 | Valid replacement | Replace 10% with 20%; no stacking. | 006, 017 | EV-004 | PASS |
| ST-DISC-003 | Invalid replacement | Submit unknown code; retain valid code and total. | 007–010, 024 | EV-005 | PASS |
| ST-DISC-004 | Repeated application | Reapply same code; no compounding. | 003 | None | PASS |
| ST-DISC-005 | Partial removal | Remove one of two distinct items; retain discount. | 013 | None | PASS |
| ST-DISC-006 | Fixed discount AJAX | Reduce subtotal from above 80 RON to below 80; discount equals subtotal and total zero without manual refresh. | 002, 018, 019 | None | PASS |
| ST-DISC-007 | Empty cart reset | Remove all items and add a new item; old code absent. | 011, 012, 014 | None | PASS |
| ST-DISC-008 | Session isolation | Use independent browser profiles; no discount transfer. | 015 | None | PASS |
| ST-DISC-009 | Checkout and order persistence | Remove discount, check checkout, submit QA cash order; no removed discount in order details. | 020 (checkout GET only) | None | PASS |

Manual results were reported without individual observed amounts or order ID. Screenshots were collected subsequently, not during the initial run. ST-DISC-004–009 have no dedicated screenshots.

Supplementary mapping: REQ-005 applies to all discount scenarios; REQ-004 additionally applies to cart state, recalculation and isolation; REQ-006 to ST-DISC-009 / AT-DISC-020; REQ-022 to POST/CSRF and session isolation. These are supplementary associations, excluded from the historical 179 formal associations.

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

An exact comparison of the archived TEST_CASES and primary RTM requirement-to-case pairs found 22 requirements, 125 formal cases, 179 unique associations, zero missing/extra/duplicate associations, and zero unknown or unmapped formal cases. Plan and RTM requirement descriptions and priorities match. These results validate design traceability, not full acceptance coverage.

| Requirement | Description | Formal associations | Reconciled technical/adapted cases |
| --- | --- | ---: | ---: |
| REQ-001 | Homepage and navigation | 6 | 0 |
| REQ-002 | Product catalog and categories | 9 | 0 |
| REQ-003 | Product details and customization | 8 | 0 |
| REQ-004 | Shopping cart management | 11 | 1 |
| REQ-005 | Discount codes | 7 | 1 |
| REQ-006 | Checkout and customer information | 12 | 0 |
| REQ-007 | Cash on delivery | 6 | 0 |
| REQ-008 | Stripe payment integration | 8 | 2 |
| REQ-009 | User registration | 6 | 0 |
| REQ-010 | Traditional login and logout | 8 | 1 |
| REQ-011 | Google authentication | 4 | 0 |
| REQ-012 | Facebook authentication | 4 | 0 |
| REQ-013 | Password recovery | 6 | 6 |
| REQ-014 | Favorites management | 6 | 0 |
| REQ-015 | Order tracking | 13 | 6 |
| REQ-016 | Order status management | 8 | 0 |
| REQ-017 | Email notifications | 7 | 1 |
| REQ-018 | Abandoned cart reminders | 5 | 0 |
| REQ-019 | Contact form | 4 | 0 |
| REQ-020 | Administration dashboard | 6 | 0 |
| REQ-021 | Responsive design | 7 | 0 |
| REQ-022 | Basic security and access control | 28 | 9 |

Fourteen requirements have only historical Pass case associations; eight requirements include one or more of the 13 reconciled technical/adapted cases. The above column counts associations, not distinct new executions. TC-PAY-002 remains historical Pass with outstanding supplementary E2E verification.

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

All historical and new results are linked to the existing formal catalog; no requirements or formal cases are added by the supplemental scripts.

**Final release decision (owner-approved, 2026-12-26): GO for controlled Local QA & Portfolio Demonstration** using fictional data and non-live services. The owner explicitly accepted the technical adaptations, 112 historical Pass results carried forward, and documented residual risks. **NO-GO for unrestricted production release.** This is a scope-limited decision, not production deployment approval or evidence of complete acceptance coverage.
