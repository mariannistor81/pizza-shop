# Pizzashop — Software Test Plan

## 1. Document Information

| Field            | Details                                                            |
| ---------------- | ------------------------------------------------------------------ |
| Project          | Pizzashop                                                          |
| Document ID      | TP-PIZZA-001                                                       |
| Version | 1.7 |
| Author           | Marian Nistor                                                      |
| Role             | Software Tester / QA Engineer (Portfolio Project)                  |
| Created          | December 19, 2026                                                  |
| Status | Final QA reconciliation approved for Local QA — documentation integration pending |
| Application Type | E-commerce Web Application                                         |
| Testing Approach | Risk-Based Testing                                                 |
| Repository       | [GitHub - Pizzashop](https://github.com/mariannistor81/pizza-shop) |
| Baseline Commit  | 7f5bbda                                                            |

### Revision History

| Version | Date       | Description                                                                                                                                                  |
| ------- | ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 1.0     | 2026-12-19 | Original approved test plan.                                                                                                                                 |
| 1.1     | 2026-12-21 | Updated QA environment, regression strategy, traceability and post-cycle status. Revision approval pending.                                                  |
| 1.2     | 2026-12-21 | Updated integration status, regression verification and remaining corrective activities. Revision approval pending.                                          |
| 1.3     | 2026-12-23 | Updated password recovery confirmation, regression strategy, evidence reconciliation, risks and remaining integration activities. Revision approval pending. |
| 1.4 | 2026-12-24 | Recorded BUG-PIZZA-002 integration, post-integration regression and closure; preserved historical formal results. |
| 1.5 | 2026-12-24 | Recorded BUG-PIZZA-001 local corrective verification, evidence and pending integration. |
| 1.6 | 2026-12-24 | Recorded BUG-PIZZA-001 integration, post-integration regression and closure disposition; preserved historical formal results. |
| 1.7 | 2026-12-26 | Recorded owner-approved Local QA reconciliation and release decision, scope limitations and preserved historical results. |

- **Last updated:** 2026-12-26
- **Test cycle:** Cycle 01 + Post-Cycle Retesting + Final QA (Local QA approval recorded)
- **Cycle 01 application reference baseline:** `1e1faeb`
- **Correction branch:** `fix/BUG-PIZZA-001`

The original planning baseline `7f5bbda` is retained. The correction branch is not an integrated release baseline.

**Current revision notice:** Owner-approved Final QA reconciliation for application baseline `5b47099bf48be57b872f841ab6020a4f4d389748` (main). Refer to the final QA section for approved Local QA dispositions, evidence limitations and release decision. Earlier baseline, defect, status and metric statements remain historical where superseded. Documentation-only pull request review and integration remain pending.

## 2. Introduction

Pizzashop is a Django-based e-commerce web application designed to support online food ordering, product customization, shopping cart management, user authentication, checkout, payment processing, and order tracking.

This test plan defines the scope, objectives, strategy, resources, risks, and acceptance criteria for validating the application.

The project also serves as a practical software testing and quality assurance portfolio, demonstrating manual testing, defect reporting, requirements traceability, regression testing, and future test automation.

## 3. Test Objectives

The primary objectives are to:

- Verify that core business functionalities operate as expected.
- Validate the complete customer ordering workflow.
- Verify product customization and price calculations.
- Validate user authentication and authorization.
- Identify functional, usability, and user interface defects.
- Verify input validation and error handling.
- Evaluate responsive behavior across selected viewport sizes.
- Perform basic security and configuration checks.
- Document test results using reproducible evidence.
- Establish a foundation for automated regression testing.

## 4. Scope of Testing

### 4.1 Features In Scope

| ID      | Functional Area                   | Priority |
| ------- | --------------------------------- | -------- |
| REQ-001 | Homepage and navigation           | Medium   |
| REQ-002 | Product catalog and categories    | High     |
| REQ-003 | Product details and customization | High     |
| REQ-004 | Shopping cart management          | Critical |
| REQ-005 | Discount codes                    | High     |
| REQ-006 | Checkout and customer information | Critical |
| REQ-007 | Cash on delivery                  | Critical |
| REQ-008 | Stripe payment integration        | Critical |
| REQ-009 | User registration                 | High     |
| REQ-010 | Traditional login and logout      | High     |
| REQ-011 | Google authentication             | High     |
| REQ-012 | Facebook authentication           | High     |
| REQ-013 | Password recovery                 | High     |
| REQ-014 | Favorites management              | Medium   |
| REQ-015 | Order tracking                    | High     |
| REQ-016 | Order status management           | High     |
| REQ-017 | Email notifications               | High     |
| REQ-018 | Abandoned cart reminders          | Medium   |
| REQ-019 | Contact form                      | Medium   |
| REQ-020 | Administration dashboard          | High     |
| REQ-021 | Responsive design                 | Medium   |
| REQ-022 | Basic security and access control | Critical |

These identifiers represent proposed test requirements derived from the application's known functionality. They will be refined during test analysis.

### Expanded Test Design

| Metric                                | Cycle 01 | Expanded catalog |
| ------------------------------------- | -------: | ---------------: |
| Requirements                          |       22 |               22 |
| Test suites                           |       22 |               22 |
| Designed test cases                   |      120 |              125 |
| Requirement-to-test-case associations |      167 |              179 |
| Requirements design coverage          |     100% |             100% |

Five additional regression procedures were added: TC-ORD-006, TC-ORD-007, TC-ORD-008, TC-PAY-007 and TC-PAY-008. They cover registered and guest order authorization and payment endpoint authorization. No new requirement identifiers were introduced. Structural and exact RTM mapping validation passed on 2026-12-21 (179/179 associations matched); comprehensive semantic review remains pending. Design coverage does not establish execution or requirement acceptance.

### 4.2 Features Out of Scope

The following activities are excluded from the current testing phase:

- Real financial transactions using live payment credentials.
- Production infrastructure testing.
- Large-scale load and stress testing.
- Advanced penetration testing.
- Comprehensive accessibility compliance certification.
- Native Android and iOS application testing.
- Exhaustive browser and physical device compatibility testing.
- Internal testing of third-party service infrastructure.

### 4.3 Password Recovery Corrective Scope

BUG-PIZZA-002 confirmation covers TC-PWD-001 through TC-PWD-006 and requirements REQ-010, REQ-013, REQ-017 and REQ-022. Five supplementary scenarios and 15 password recovery automated tests provide additional targeted coverage without adding formal cases or requirement associations. The 22 requirements, 125 formal cases and 179 associations remain unchanged.

## 5. Test Strategy

A risk-based testing approach will be used to prioritize critical business workflows and functionalities with the highest potential impact on customers.

### 5.1 Testing Types

| Testing Type           | Purpose                                                                     |
| ---------------------- | --------------------------------------------------------------------------- |
| Smoke Testing          | Verify that essential application functionalities are operational.          |
| Functional Testing     | Validate individual features against expected behavior.                     |
| Integration Testing    | Verify interactions between application components and external services.   |
| End-to-End Testing     | Validate complete customer workflows.                                       |
| Regression Testing     | Verify that existing functionalities remain operational after changes.      |
| Negative Testing       | Validate application behavior with invalid or unexpected inputs.            |
| Exploratory Testing    | Discover defects through structured investigation.                          |
| UI Testing             | Verify visual consistency and interface behavior.                           |
| Usability Testing      | Evaluate navigation and ease of use.                                        |
| Responsive Testing     | Verify layout behavior across selected viewport sizes.                      |
| Basic Security Testing | Verify authentication, authorization, and sensitive configuration handling. |
| Compatibility Testing  | Evaluate application behavior in selected browsers.                         |

### 5.2 Test Design Techniques

The following techniques will be applied where appropriate:

- Equivalence Partitioning (EP).
- Boundary Value Analysis (BVA).
- Decision Table Testing.
- State Transition Testing.
- Error Guessing.
- Checklist-Based Testing.

### 5.3 Test Execution Approach

The original strategy prioritized manual execution. Cycle 01 manual execution and reporting are complete; subsequent changes require confirmation and risk-based regression testing.

Test cases will include preconditions, test data, execution steps, expected results, actual results, execution status, and supporting evidence where applicable.

Stable and repeatable scenarios will subsequently be considered for automated regression testing.

### 5.4 Confirmation and Regression Strategy

For each correction, reproduce or reference the original failure, verify the fix on a dedicated branch, exercise authorized and unauthorized paths, and record actual results, environment, date and evidence. Preserve historical execution records and distinguish targeted retests from full formal procedures. Reopen defects when confirmation fails.

For BUG-PIZZA-003, cover registered owner access, other-user and anonymous denial, guest checkout and session isolation, and authorization of order detail, payment initiation and payment confirmation. Verify authorized payment using Stripe Sandbox only. Execute the five new formal regression procedures before claiming full formal coverage. Repeat relevant checks after integration into main.

### 5.5 Automated Testing Strategy

Use Django TestCase and Test Client with isolated temporary test databases. Mock external Stripe calls for deterministic authorization and payment response tests; verify actual provider integration separately in Sandbox. Run targeted tests and the full discovered suite before integration and repeat after integration.

The current suite in `order/tests.py` contains 11 passing tests for BUG-PIZZA-003. Both targeted and full runs discovered the same 11 tests; this does not establish broad regression or code coverage. Expand automation for password recovery, discount handling and other critical workflows as corrections progress. Continuous integration remains planned.

### 5.6 BUG-PIZZA-002 Confirmation and Regression Update

The preceding strategy records the earlier BUG-PIZZA-003 baseline. Password recovery confirmation on 2026-12-23 passed six of six formal retests (TC-PWD-001 and TC-PWD-002 adapted to local file-based email capture), five of five supplementary scenarios (40/40 checkpoints), and 126/126 additional CSRF verification checks. Cover valid and unknown email requests, successful reset, invalid, used and expired tokens, mismatched and weak passwords, invalid or empty email inputs, and missing or mismatched CSRF tokens. Preserve original Fail and Blocked results.

The local suite now contains 15 password recovery tests in `accounts/tests.py` and 11 order authorization tests in `order/tests.py` (26 distinct tests). Two targeted and two full runs passed 82/82 test executions in 61.466 seconds total. Stripe calls were mocked in automated regression; no new Sandbox transaction was performed. Repeat relevant checks before and after integration; no post-integration BUG-PIZZA-002 results or code coverage are claimed.

## 6. Test Environment

### 6.1 Software Environment

| Component            | Configuration                    |
| -------------------- | -------------------------------- |
| Operating System     | Windows                          |
| Programming Language | Python 3.14.5                    |
| Web Framework        | Django 6.0.7                     |
| Database             | SQLite                           |
| IDE                  | Visual Studio Code / PyCharm     |
| Version Control      | Git                              |
| Repository Hosting   | GitHub                           |
| Primary Browser      | Google Chrome                    |
| Additional Browser   | Microsoft Edge — planned         |
| Mobile Testing       | Chrome DevTools device emulation |
| Application URL      | <http://127.0.0.1:8000/>         |
| Administration URL   | <http://127.0.0.1:8000/admin/>   |

### 6.2 External Services

| Service        | Purpose                                 |
| -------------- | --------------------------------------- |
| Google OAuth   | Social authentication                   |
| Facebook OAuth | Social authentication                   |
| Stripe         | Online payment processing               |
| Gmail SMTP     | Email delivery                          |
| ngrok          | Temporary HTTPS tunneling when required |

External service testing depends on valid configuration, service availability, and appropriate test credentials.

### 6.3 Test Data Management

Testing will use dedicated test accounts, fictional customer information, and controlled test data.

The following information must not be included in public documentation or test evidence:

- Real customer personal information.
- Passwords and authentication credentials.
- API keys and access tokens.
- Payment card information.
- Private environment configuration files.
- Local database files.

Stripe testing will use test mode and official test payment data only.

### 6.4 Isolated Local QA Configuration

| Component                | Configuration            |
| ------------------------ | ------------------------ |
| Settings module          | `pizzashop.settings_qa`  |
| QA application URL       | <http://127.0.0.1:8001/> |
| QA database              | `db_qa.sqlite3`          |
| QA media                 | `media_qa`               |
| Email capture            | File-based, `qa_emails`  |
| Background scheduler     | Disabled                 |
| Payment integration      | Stripe test mode only    |
| Session and CSRF cookies | Separate QA cookies      |

Start the isolated QA server with:

```powershell
python manage.py runserver 127.0.0.1:8001 --settings=pizzashop.settings_qa
```

The URLs in section 6.1 refer to local development, not the isolated QA server. Before retesting, verify Django checks, applied migrations, isolation, test credentials, scheduler configuration and server availability. Use fictional data and independent browser sessions; incognito windows may share cookies until all are closed. All 13 readiness checks for the BUG-PIZZA-003 retest passed. Do not expose private configuration or payment session identifiers in public evidence.

### 6.5 Password Recovery QA Controls

Use the isolated QA configuration above with fictional accounts, file-based email capture and a password reset timeout of 259200 seconds (72 hours). Four password validators are configured. TC-PWD-001 and TC-PWD-002 use local email files instead of real SMTP delivery. Automated tests use isolated temporary databases; additional CSRF checks explicitly enforce CSRF validation, use controlled email capture and roll back account changes. Do not expose credentials, reset links or tokens. Real SMTP delivery and production configuration remain outside the verified corrective scope.

## 7. Entry Criteria

Formal test execution may begin when:

- The application starts successfully.
- Required dependencies are installed.
- Django system checks report no issues.
- Required database migrations are applied.
- The test environment is available.
- Test data and test accounts are prepared.
- Test cases have been documented.
- External services are configured for the scenarios that require them.

## 8. Exit Criteria

The proposed testing completion criteria are:

- All planned critical and high-priority test cases have been executed or explicitly documented as blocked.
- At least 95% of executable planned test cases have been executed.
- At least 95% of executed test cases with a Pass or Fail result have passed.
- No unresolved critical or high-severity defects remain for an unconditional release recommendation.
- All identified defects have been documented.
- Relevant regression testing has been completed.
- Blocked and untested functionalities have been clearly identified.
- Test evidence and results have been documented.
- The Test Summary Report has been completed.

Failure to meet these criteria must be documented and reflected in the final quality assessment.

### 8.1 Current Exit Criteria Assessment

The original exit criteria above remain unchanged. Apply the execution-rate formula in section 14.1; blocked cases are not executed and remain in the denominator unless Not Applicable.

| Criterion                                                | Cycle 01                    | Current assessment                                                                                                                                 |
| -------------------------------------------------------- | --------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| Execution rate at least 95%                              | 95.00%                      | Expanded catalog 91.20% (114/125); below target                                                                                                    |
| Pass rate at least 95%                                   | 98.25%                      | Historical target met; no new full-cycle rate                                                                                                      |
| Requirements design coverage                             | 100%                        | 22/22 mapped; not acceptance coverage                                                                                                              |
| No unresolved Critical or High defects | Two High | Zero within the reported defect register; met |
| Critical/high-priority execution and relevant regression | Historical results recorded | Five new formal procedures Not Run; both corrective post-integration regressions passed |

Release recommendation remains **NO-GO**. Both High defects are closed within QA scope, but expanded formal execution remains below 95% and production readiness is not established. Refer to [TEST_SUMMARY_REPORT.md](TEST_SUMMARY_REPORT.md).

## 9. Test Deliverables

| Deliverable                      | File                                     |
| -------------------------------- | ---------------------------------------- |
| Test Plan                        | TEST_PLAN.md                             |
| Test Cases                       | TEST_CASES.md                            |
| Test Execution Results           | TEST_EXECUTION.md                        |
| Defect Reports                   | BUG_REPORTS.md                           |
| Requirements Traceability Matrix | RTM.md                                   |
| Test Summary Report              | TEST_SUMMARY_REPORT.md                   |
| Test Evidence                    | evidence/                                |
| Automated Test Suite             | `order/tests.py` and `accounts/tests.py` |

## 10. Roles and Responsibilities

| Role                     | Responsible Person |
| ------------------------ | ------------------ |
| Project Owner            | Marian Nistor      |
| Developer                | Marian Nistor      |
| Test Planning            | Marian Nistor      |
| Test Design              | Marian Nistor      |
| Manual Test Execution    | Marian Nistor      |
| Defect Reporting         | Marian Nistor      |
| Regression Testing       | Marian Nistor      |
| Test Automation          | Marian Nistor      |
| Final Quality Assessment | Marian Nistor      |

This is an individual portfolio project. Development and testing responsibilities are performed by the same person, which limits independent quality assessment.

## 11. Risks and Mitigation

| Risk ID  | Risk                                | Impact | Mitigation                                                                              |
| -------- | ----------------------------------- | ------ | --------------------------------------------------------------------------------------- |
| RISK-001 | Incorrect product price calculation | High   | Validate size, topping, drink, and quantity combinations.                               |
| RISK-002 | Incorrect order totals              | High   | Verify cart and checkout calculations.                                                  |
| RISK-003 | Payment integration failure         | High   | Execute Stripe test-mode scenarios.                                                     |
| RISK-004 | Authentication service failure      | High   | Validate available authentication methods.                                              |
| RISK-005 | Exposure of sensitive information   | High   | Use environment variables, sanitized evidence, and Git checks.                          |
| RISK-006 | Email delivery failure              | Medium | Verify SMTP configuration and notification delivery.                                    |
| RISK-007 | Responsive layout defects           | Medium | Test selected desktop and mobile viewport sizes.                                        |
| RISK-008 | Regression after code changes       | High   | Maintain and execute regression test cases.                                             |
| RISK-009 | Limited browser and device coverage | Medium | Document coverage and expand compatibility testing when possible.                       |
| RISK-010 | External service unavailability     | Medium | Record blocked tests and repeat them when services become available.                    |
| RISK-011 | Limited independent testing         | Medium | Use explicit expected results, reproducible evidence, and structured regression checks. |

### 11.1 Post-Cycle Risk Update

| Risk                          | Assessment and planned mitigation                                                                                                                                                           |
| ----------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Unauthorized order disclosure | Integrated into main and verified within the documented QA scope.                                                                                                                           |
| Guest order access            | Session-dependent; legacy guest orders without an associated session are not automatically accessible. Assess recovery requirements.                                                        |
| Password recovery unavailable | Closed within verified QA scope; real SMTP remains unverified. |
| Discount removal              | Medium; clarify expected behavior, correct and retest.                                                                                                                                      |
| Payment processing            | Partial regression coverage; guest online payment, dashboard reconciliation, session manipulation, webhook replay, concurrency and idempotency require further verification as appropriate. |
| Public evidence               | Both BUG-PIZZA-003 screenshots visually reviewed and sanitized; fictional order data confirmed and PNG metadata removal verified.                                                           |

Other original risks remain applicable unless explicitly reassessed. Production, physical devices and comprehensive security testing remain outside the verified local scope.

### 11.2 Password Recovery Residual Risks

Real SMTP delivery, comprehensive security and token timing analysis, production behavior and code coverage remain unverified. Selected token, password validation and CSRF scenarios passed locally. Repeat regression after integration. BUG-PIZZA-002 evidence has 12 registered references, 11 available and verified files; the original defect screenshot is unavailable. Two supplementary scenarios have no dedicated screenshots. Historical evidence sanitization changes outside this correction remain deferred.

## 12. Defect Management

Each confirmed defect will receive a unique identifier using the following format:

`BUG-PIZZA-NNN` (project-specific implementation of the original `BUG-XXX` convention)

Defect reports will contain:

- Defect ID and title.
- Application module.
- Environment and application version.
- Preconditions.
- Steps to reproduce.
- Expected result.
- Actual result.
- Severity.
- Priority.
- Status.
- Supporting evidence.
- Retest result, where applicable.

### 12.1 Defect Severity

| Severity | Description                                                                                   |
| -------- | --------------------------------------------------------------------------------------------- |
| Critical | Essential functionality is unavailable, or a serious security or data integrity issue exists. |
| High     | Major functionality fails without a reasonable workaround.                                    |
| Medium   | Functionality is partially affected or a reasonable workaround exists.                        |
| Low      | Minor visual, usability, or cosmetic issue with limited functional impact.                    |

### 12.2 Defect Priority

| Priority | Description                    |
| -------- | ------------------------------ |
| P1       | Immediate resolution required. |
| P2       | High-priority resolution.      |
| P3       | Normal planned resolution.     |
| P4       | Low-priority improvement.      |

### 12.3 Defect Lifecycle

The standard defect lifecycle is:

`New → Open → In Progress → Fixed → Retest → Closed`

Alternative statuses include Reopened, Deferred, Rejected, and Duplicate.

Severity and priority will be evaluated separately.

### 12.4 Defect Resolution and Retest Status

| Defect        | Severity | Priority | Status as of 2026-12-21                               |
| ------------- | -------- | -------- | ----------------------------------------------------- |
| BUG-PIZZA-001 | Medium   | P3       | New                                                   |
| BUG-PIZZA-002 | High     | P2       | New                                                   |
| BUG-PIZZA-003 | High     | P1       | Closed within verified QA scope; integrated into main |

Retest RT-PIZZA-003-001 passed 11 unique automated tests and nine manual scenarios, including Stripe Sandbox order #9. The 12 Stripe checkpoints are part of one manual scenario, not additional tests. Closure rate is 1/3 (33.33%). Preserve original Cycle 01 failures and blocked results; record confirmation separately. See [BUG_REPORTS.md](BUG_REPORTS.md) and [TEST_EXECUTION.md](TEST_EXECUTION.md).

### 12.5 Current Defect Status — 2026-12-24

| Defect        | Severity | Priority | Status                                                |
| ------------- | -------- | -------- | ----------------------------------------------------- |
| BUG-PIZZA-001 | Medium   | P3       | New                                                   |
| BUG-PIZZA-002 | High     | P2       | Closed                   |
| BUG-PIZZA-003 | High     | P1       | Closed within verified QA scope; integrated into main |

Defect closure and verified corrective progress are both 2/3 (66.67%). BUG-PIZZA-002 is closed within verified QA scope. BUG-PIZZA-001 remains New.

## 13. Test Execution Status

| Status         | Description                                                                        |
| -------------- | ---------------------------------------------------------------------------------- |
| Not Run        | The test has not been executed.                                                    |
| Pass           | The actual result matches the expected result.                                     |
| Fail           | The actual result differs from the expected result.                                |
| Blocked        | The test cannot be executed because of an external dependency or unresolved issue. |
| Not Applicable | The test does not apply to the selected configuration or scope.                    |

Formal status changes require execution of the documented procedure or an explicitly approved equivalent. Targeted retest results are recorded separately. TC-ORD-005 retains its historical Fail result; the five additional formal cases remain Not Run despite equivalent or partial targeted coverage.

The original TC-PWD-001 Fail and TC-PWD-002 through TC-PWD-006 Blocked results remain historical records. All six local corrective retests passed; the first two used the documented file-based adaptation. Supplementary and automated results are recorded separately and do not change formal Cycle 01 totals.

## 14. Test Metrics

The following metrics will be collected:

- Total planned test cases.
- Total executed test cases.
- Passed test cases.
- Failed test cases.
- Blocked test cases.
- Not executed test cases.
- Not applicable test cases.
- Test execution rate.
- Test pass rate.
- Defects by severity and priority.
- Requirements coverage.
- Regression testing results.

### 14.1 Metric Calculation

#### Execution Rate

Execution Rate (%) = (Passed + Failed) / (Total Planned − Not Applicable) × 100

#### Pass Rate

Pass Rate (%) = Passed / (Passed + Failed) × 100

#### Requirements Coverage

Requirements Coverage (%) = (Requirements with Test Cases / Total In-Scope Requirements) × 100

Metrics with a zero denominator will be reported as not applicable.

### 14.2 Reporting and Reconciliation

Report Cycle 01 separately from post-cycle retesting. Historical results: 120 planned, 112 Pass, two Fail, six Blocked, 114 executed. Expanded catalog: 125 designed, the same historical results and five Not Run. Do not combine smoke checks, repeated automated runs, manual retests or Stripe checkpoints with formal execution totals. Track defect closure rate as closed defects divided by total reported defects. Distinguish requirements design coverage from execution and code coverage.

### 14.3 Corrective Verification Metrics

| Metric                          | BUG-PIZZA-002 result                               |
| ------------------------------- | -------------------------------------------------- |
| Formal local retests            | 6/6 Pass                                           |
| Supplementary scenarios         | 5/5 Pass                                           |
| Supplementary checkpoints       | 40/40                                              |
| Additional CSRF checks          | 126/126                                            |
| Distinct automated tests        | 26 (15 password recovery + 11 order authorization) |
| Automated executions | 134/134 across six runs; historical four-run duration 61.466 seconds |
| Evidence availability           | 11/12 (91.67%)                                     |
| Available evidence verification | 11/11 (100%)                                       |
| Available evidence inventory    | 8 PNG + 3 Markdown; 656995 bytes                   |
| Defect closure | 2/3 (66.67%) |
| Verified corrective progress    | 2/3 (66.67%)                                       |

The original evidence reference EV-002-001 is unavailable. Do not count repeated automated executions, supplementary checkpoints or CSRF checks as additional formal cases. Historical execution rates remain 95.00% (114/120) and 91.20% (114/125 expanded); historical pass rate remains 98.25% (112/114).

## 15. Test Schedule

| Phase    | Activity                              | Current status                                                                   |
| -------- | ------------------------------------- | -------------------------------------------------------------------------------- |
| Phase 1  | Test planning                         | Cycle 01 complete; revision approval pending                                     |
| Phase 2  | Test analysis and design              | 125 cases documented; structural validation passed                               |
| Phase 3  | Test environment and data preparation | Cycle 01 and both corrective local QA preparations complete                      |
| Phase 4  | Manual test execution                 | Cycle 01 and targeted retesting complete; five formal cases Not Run              |
| Phase 5 | Defect investigation and reporting | Cycle 01 complete; one Medium defect unresolved |
| Phase 6 | Retesting and regression testing | BUG-PIZZA-003 and BUG-PIZZA-002 integrated and verified |
| Phase 7  | Requirements traceability             | Structural and exact mapping passed; semantic review pending                     |
| Phase 8  | Test summary and quality assessment   | Updated; NO-GO; formal approval pending                                          |
| Phase 9  | Automated testing                     | 26 distinct tests implemented; further expansion pending                         |
| Phase 10 | Continuous integration                | Planned                                                                          |

The schedule is activity-based and may be adjusted according to testing progress, defect resolution, and external service availability.

## 16. Preliminary Validation and Limitations

Preliminary manual checks have previously been performed for selected application functionalities, including:

- Homepage and product catalog.
- Product images and categories.
- Product size selection.
- Shopping cart operations.
- Traditional login.
- Favorites.
- Checkout page availability.
- Administration dashboard.
- Google authentication.
- SMTP email delivery.

These preliminary checks do not replace formal test execution.

The following areas require further validation:

- Stripe test-mode payment transactions.
- Facebook authentication.
- Complete product customization price calculations.
- Discount code scenarios.
- Password recovery workflows.
- Cross-browser compatibility.
- Physical mobile device compatibility.
- Automated regression testing.

Potential user interface and content issues observed during preliminary exploration require investigation before being classified as confirmed defects.

### 16.1 Current Validation and Remaining Work

The preliminary observations above are historical. Cycle 01 formal testing is documented in [TEST_EXECUTION.md](TEST_EXECUTION.md). Stripe Sandbox payment and targeted order authorization regression were subsequently verified locally. This does not imply comprehensive payment, browser, device or security coverage.

BUG-PIZZA-003 integration and post-integration automated verification are complete. BUG-PIZZA-002 local corrective verification passed. Remaining work includes consolidated documentation validation, pre-integration regression, integration and post-integration verification of BUG-PIZZA-002, correction and retesting of BUG-PIZZA-001, execution of the five new formal cases, real SMTP verification, broader regression as appropriate, semantic RTM review and formal documentation approval. No complete 125-case regression cycle or production validation has been performed.

## 17. Approval and Completion

Version 1.0 was approved before formal test execution. Version 1.4 requires review and approval; historical approval does not automatically apply to this revision.

The final quality assessment will be based on documented test results, defect status, requirements coverage, known limitations, and the defined exit criteria.

| Role           | Name          | Status         |
| -------------- | ------------- | -------------- |
| Project Owner  | Marian Nistor | Pending Review |
| QA Responsible | Marian Nistor | Pending Review |

## 18. References

- Pizzashop project README.
- Pizzashop technical setup documentation.
- Application source code.
- Application screenshots.
- ISTQB Foundation Level testing concepts.
- Django documentation.
- Stripe testing documentation.

---

Prepared by Marian Nistor.

Software Testing | Quality Assurance | Python Development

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

Risk-based corrective scope includes cart state, discount calculation, replacement, session isolation, checkout and POST/CSRF. Manual cash checkout is not live Stripe verification. Evidence gaps are accepted for documentation of reported results, subject to formal review; no fabricated screenshots or order IDs.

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

### Final QA method and scope

QA-FINAL-01/01A/02 confirmed the exact SHA, clean working tree, origin/main agreement, Git object integrity, Python 3.14.5, Django 6.0.7, dependency consistency and 50 versioned test methods. QA-FINAL-03A confirmed ancestry of corrective merges 6d0b094, e623f53 and 5966a3d; 19/19 referenced evidence files tracked and non-empty; QA database, media, email, cookies and scheduler isolation; configured Stripe test mode. QA-FINAL-04A reported zero Django system-check issues and no pending migrations. Neither test runs nor this documentation-only revision alter the evaluated application code.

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

### Exit criteria assessment

| Exit criterion (TEST_PLAN section 8) | Final QA assessment |
| --- | --- |
| Critical/High planned cases executed or explicitly documented blocked | Met within the approved reconciled Local QA scope; historical carry-forward and adaptations accepted. |
| Execution rate >= 95% | Met in approved Local QA reconciliation (125/125 = 100%); not a fresh complete cycle. |
| Pass rate >= 95% | Met in approved Local QA reconciliation (125/125 = 100%); not a fresh complete cycle. |
| No unresolved Critical/High defects | Met within the identified defect register; three corrective integrations confirmed. |
| All identified defects documented | Three identified defects documented; historical evidence limitations accepted for Local QA. |
| Relevant regression completed | Full versioned regression 50/50 and targeted verification passed; supplementary Stripe E2E and broader release verification remain incomplete. |
| Blocked and untested functionalities identified | Met for approved Local QA catalog reconciliation; external services and residual scope limits explicitly retained. |
| Evidence and results documented | Operator outputs summarized; 19 referenced evidence files inventoried; independent evidence review not performed; limitation accepted for Local QA. |
| Test Summary Report completed | Summary completed; Local QA release decision approved; documentation PR integration pending. |

### Residual risks and final release decision

- Local QA, Django Test Client and temporary in-memory SQLite; technical adaptations do not validate actual browser interactions for the adapted cases. No full fresh 125-case cycle.
- Stripe calls in the automated suites were mocked or blocked using intercepted Python socket operations and fake keys; simulated payment states establish endpoint authorization behavior, not an actual transaction. TC-PAY-002 complete Stripe test-mode transaction with Dashboard and Django Admin checks remains outstanding.
- File-based and in-memory email capture only; actual SMTP delivery is not verified.
- Favicon SVG well-formedness, homepage HTTP 200 and rendered icon link passed; browser display/caching not independently checked.
- No CI check configuration was detected in the repository, and no independent QA review, comprehensive security test, code coverage, load/performance or production deployment verification was established. Cross-browser and physical mobile-device coverage remain limited.
- The six-document archive hash matched the operator export; 19 linked evidence files were tracked and non-empty with recorded SHA256 values. One BUG-PIZZA-001 regression log hash matched the documented reference. The other binaries were not visually or semantically reviewed in this session. Current run results are summarized from operator-supplied terminal output; raw external logs have not been independently archived in this revision.

**Final release decision (owner-approved, 2026-12-26): GO for controlled Local QA & Portfolio Demonstration** using fictional data and non-live services. The owner explicitly accepted the technical adaptations, 112 historical Pass results carried forward, and documented residual risks. **NO-GO for unrestricted production release.** This is a scope-limited decision, not production deployment approval or evidence of complete acceptance coverage.
