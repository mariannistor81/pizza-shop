# Pizzashop — Software Test Plan

## 1. Document Information

| Field            | Details                                                            |
| ---------------- | ------------------------------------------------------------------ |
| Project          | Pizzashop                                                          |
| Document ID      | TP-PIZZA-001                                                       |
| Version          | 1.0                                                                |
| Author           | Marian Nistor                                                      |
| Role             | Software Tester / QA Engineer (Portfolio Project)                  |
| Created          | December 19, 2026                                                  |
| Status           | Approved                                                           |
| Application Type | E-commerce Web Application                                         |
| Testing Approach | Risk-Based Testing                                                 |
| Repository       | [GitHub - Pizzashop](https://github.com/mariannistor81/pizza-shop) |
| Baseline Commit  | 7f5bbda                                                            |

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

Testing will initially be performed manually.

Test cases will include preconditions, test data, execution steps, expected results, actual results, execution status, and supporting evidence where applicable.

Stable and repeatable scenarios will subsequently be considered for automated regression testing.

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

## 9. Test Deliverables

| Deliverable                      | File                                |
| -------------------------------- | ----------------------------------- |
| Test Plan                        | TEST_PLAN.md                        |
| Test Cases                       | TEST_CASES.md                       |
| Test Execution Results           | TEST_EXECUTION.md                   |
| Defect Reports                   | BUG_REPORTS.md                      |
| Requirements Traceability Matrix | REQUIREMENTS_TRACEABILITY_MATRIX.md |
| Test Summary Report              | TEST_SUMMARY_REPORT.md              |
| Test Evidence                    | evidence/                           |
| Automated Test Suite             | To be defined                       |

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

## 12. Defect Management

Each confirmed defect will receive a unique identifier using the following format:

`BUG-XXX`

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

## 13. Test Execution Status

| Status         | Description                                                                        |
| -------------- | ---------------------------------------------------------------------------------- |
| Not Run        | The test has not been executed.                                                    |
| Pass           | The actual result matches the expected result.                                     |
| Fail           | The actual result differs from the expected result.                                |
| Blocked        | The test cannot be executed because of an external dependency or unresolved issue. |
| Not Applicable | The test does not apply to the selected configuration or scope.                    |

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

## 15. Test Schedule

| Phase    | Activity                              | Status      |
| -------- | ------------------------------------- | ----------- |
| Phase 1  | Test planning                         | In Progress |
| Phase 2  | Test analysis and design              | Planned     |
| Phase 3  | Test environment and data preparation | Planned     |
| Phase 4  | Manual test execution                 | Planned     |
| Phase 5  | Defect investigation and reporting    | Planned     |
| Phase 6  | Retesting and regression testing      | Planned     |
| Phase 7  | Requirements traceability             | Planned     |
| Phase 8  | Test summary and quality assessment   | Planned     |
| Phase 9  | Automated testing                     | Planned     |
| Phase 10 | Continuous integration                | Planned     |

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

## 17. Approval and Completion

The test plan will be reviewed before formal test execution.

The final quality assessment will be based on documented test results, defect status, requirements coverage, known limitations, and the defined exit criteria.

| Role           | Name          | Status   |
| -------------- | ------------- | -------- |
| Project Owner  | Marian Nistor | Approved |
| QA Responsible | Marian Nistor | Approved |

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
