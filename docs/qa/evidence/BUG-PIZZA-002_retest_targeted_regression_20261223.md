# Targeted Automated Regression Evidence

## 1. Evidence identification

| Attribute | Value |
| --- | --- |
| Evidence ID | EV-002-011 |
| Defect ID | BUG-PIZZA-002 |
| Execution date | 2026-12-23 |
| Branch | `fix/BUG-PIZZA-002` |
| Environment | Local QA |
| Settings | `pizzashop.settings_qa` |
| Python | 3.14.5 |
| Django | 6.0.7 |
| Test suite | `accounts.tests` |
| Result | PASS |

## 2. Execution method

```powershell
python manage.py test accounts.tests --settings=pizzashop.settings_qa --verbosity=2 --noinput
```

Pre-execution verification reported zero system check issues, 16 untracked files (six templates, one test file and nine evidence files), and no staged files. All 11 environment checks passed.

## 3. Individual results and traceability

| Test ID | Scenario | Related test | Result |
| --- | --- | --- | --- |
| AT-PWD-001 | Recovery form accessibility | TC-PWD-001 | PASS |
| AT-PWD-002 | Registered email reset request | TC-PWD-001 | PASS |
| AT-PWD-003 | Unknown email generic response | TC-PWD-002 | PASS |
| AT-PWD-004 | Successful password reset | TC-PWD-003 | PASS |
| AT-PWD-005 | Invalid reset token rejection | TC-PWD-004 | PASS |
| AT-PWD-006 | Previously used token rejection | TC-PWD-005 | PASS |
| AT-PWD-007 | Mismatched password rejection | TC-PWD-006 | PASS |
| AT-PWD-008 | Empty email rejection | ST-PWD-001 | PASS |
| AT-PWD-009 | Invalid email format rejection | ST-PWD-002 | PASS |
| AT-PWD-010 | Weak password rejection | ST-PWD-003 | PASS |
| AT-PWD-011 | Expired reset token rejection | ST-PWD-004 | PASS |
| AT-PWD-012 | Recovery POST without CSRF token | ST-PWD-005 A | PASS |
| AT-PWD-013 | Recovery POST with incorrect CSRF token | ST-PWD-005 B | PASS |
| AT-PWD-014 | Confirmation POST without CSRF token | ST-PWD-005 C | PASS |
| AT-PWD-015 | Confirmation POST with incorrect CSRF token | ST-PWD-005 D | PASS |

Related requirements across the mapped scenarios: REQ-010, REQ-013, REQ-017 and REQ-022. Mapping indicates related coverage, not complete verification of every requirement or formal test procedure.

- `PasswordResetTests`: 11/11 passed.
- `PasswordResetCSRFTests`: 4/4 passed.

## 4. Execution results

| Metric | Initial execution (6.8.7) | Evidence execution (6.9.2.11.B) |
| --- | ---: | ---: |
| Tests discovered | 15 | 15 |
| Tests executed | 15 | 15 |
| Tests passed | 15 | 15 |
| Failures | 0 | 0 |
| Errors | 0 | 0 |
| Skipped tests | 0 | 0 |
| Pass rate | 100% | 100% |
| Duration (seconds) | 9.801 | 10.492 |
| Final result | OK | OK |

Current execution exit code: 0. Duration difference: +0.691 seconds (+7.05%); this is not a controlled performance benchmark.

## 5. Database isolation and system checks

The reported output confirms creation of the temporary SQLite test database `file:memorydb_default?mode=memory&cache=shared`, synchronization of unmigrated applications, successful application of all listed migrations, zero system check issues and successful test database destruction.

Selected terminal output from the current execution:

```text
Found 15 test(s).
Creating test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...
System check identified no issues (0 silenced).
Ran 15 tests in 10.492s

OK
Destroying test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...

--- TARGETED REGRESSION EXIT CODE ---
0
```

## 6. Assessment and limitations

All 14 execution assessment criteria passed. No new defect was confirmed in the covered scenarios. The two successful suite executions represent 15 distinct automated tests, not 30 distinct tests. This evidence is a consolidated summary of reported terminal results with selected excerpts, not a complete raw execution log.

The suite uses isolated test data and an in-memory email backend. Real SMTP delivery, production behavior, code coverage measurement, exhaustive security testing and full application regression are outside this evidence scope. The successful reset test uses a programmatically generated token; email link generation is checked separately. No controlled performance conclusion is drawn from the execution durations.

## 7. Final result

**PASS — 15/15 targeted automated tests passed.**

Local evidence file verification and full regression evidence collection remain separate steps. This result alone does not close BUG-PIZZA-002 or authorize release.
