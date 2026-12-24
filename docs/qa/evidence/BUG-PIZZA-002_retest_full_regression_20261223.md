# Full Automated Regression Evidence

## 1. Evidence identification

| Attribute | Value |
| --- | --- |
| Evidence ID | EV-002-012 |
| Primary defect | BUG-PIZZA-002 |
| Related defect | BUG-PIZZA-003 |
| Execution date | 2026-12-23 |
| Environment | Local QA |
| Branch | `fix/BUG-PIZZA-002` |
| Python / Django | 3.14.5 / 6.0.7 |
| Result | PASS |

## 2. Execution method and preconditions

```powershell
python manage.py test --settings=pizzashop.settings_qa --verbosity=2 --noinput
```

Pre-execution checks (6.9.2.12.A): both test files existed, the QA system check returned zero issues and exit code 0, and Git reported zero tracked changes, zero staged files, 10 untracked evidence files and 17 untracked files overall. All 11 pre-execution checks passed.

The runner created an isolated in-memory SQLite database, synchronized unmigrated applications, applied migrations, ran the tests and reported destruction of the test database. The execution was not restricted to a particular test module.

## 3. Execution results

| Metric | Actual |
| --- | ---: |
| Discovered / executed | 26 / 26 |
| Passed | 26 |
| Failures / errors / skipped | 0 / 0 / 0 |
| Pass rate | 100% |
| PasswordResetTests | 11/11 |
| PasswordResetCSRFTests | 4/4 |
| OrderAuthorizationTests | 11/11 |
| Duration | 22.150 s |
| System check issues | 0 |
| Process exit code | 0 |

## 4. Individual password reset results

| Test ID | Observed test description | Result |
| --- | --- | --- |
| AT-PWD-001 | The password recovery form is accessible. | PASS |
| AT-PWD-002 | A registered email receives a valid reset link. | PASS |
| AT-PWD-003 | Unknown emails receive a generic response. | PASS |
| AT-PWD-004 | A valid token permits a successful reset. | PASS |
| AT-PWD-005 | An invalid reset token cannot change a password. | PASS |
| AT-PWD-006 | A consumed reset token cannot be reused. | PASS |
| AT-PWD-007 | Different passwords are rejected. | PASS |
| AT-PWD-008 | An empty email is rejected. | PASS |
| AT-PWD-009 | An invalid email format is rejected. | PASS |
| AT-PWD-010 | Password validators reject a weak password. | PASS |
| AT-PWD-011 | An expired reset token is rejected. | PASS |
| AT-PWD-012 | Recovery POST without CSRF returns HTTP 403. | PASS |
| AT-PWD-013 | Recovery POST with incorrect CSRF returns 403. | PASS |
| AT-PWD-014 | Confirmation POST without CSRF returns 403. | PASS |
| AT-PWD-015 | Confirmation POST with incorrect CSRF returns 403. | PASS |

## 5. Individual order regression results

| Test method | Result |
| --- | --- |
| `test_anonymous_user_cannot_access_registered_users_order` | PASS |
| `test_guest_can_access_own_order` | PASS |
| `test_guest_cannot_access_other_guests_order` | PASS |
| `test_guest_checkout_assigns_order_to_session` | PASS |
| `test_user_can_access_own_order` | PASS |
| `test_user_can_confirm_payment_for_own_order` | PASS |
| `test_user_can_initiate_payment_for_own_order` | PASS |
| `test_user_cannot_access_nonexistent_order` | PASS |
| `test_user_cannot_access_other_users_order` | PASS |
| `test_user_cannot_access_other_users_payment_success` | PASS |
| `test_user_cannot_initiate_payment_for_other_users_order` | PASS |

## 6. Traceability and consolidated results

Password reset tests relate to BUG-PIZZA-002 and the password recovery and security requirements (REQ-013, REQ-022), with authentication and email integration also addressed (REQ-010, REQ-017). Order authorization and payment regression relates to BUG-PIZZA-003 (REQ-008, REQ-015, REQ-022). These are scope-level links, not a claim of complete requirement coverage.

| Execution | Passed | Duration | Result |
| --- | ---: | ---: | --- |
| 6.8.7 Initial targeted | 15/15 | 9.801 s | PASS |
| 6.8.8 Initial full | 26/26 | 19.023 s | PASS |
| 6.9.2.11.B Evidence targeted | 15/15 | 10.492 s | PASS |
| 6.9.2.12.B Evidence full | 26/26 | 22.150 s | PASS |

Four successful suite executions represent 82 successful individual test executions across 26 distinct automated cases. They must not be counted as 82 distinct cases or added to historical formal execution metrics. The latest full run took 3.127 s longer (16.44%); this is not a controlled performance benchmark.

## 7. Limitations and assessment

- This is local QA evidence, not production or CI verification.
- Full regression means all discovered automated tests, not all 125 formal cases.
- Code coverage was not measured. Real SMTP delivery and live Stripe transactions were not tested by this suite; payment integration tests use mocks.
- No new defect was confirmed in the covered scenarios. This does not establish absence of defects outside the tested scope.
- BUG-PIZZA-002 remains open pending review and integration. Original defect evidence EV-002-001 remains unavailable.
- Local file integrity verification is pending.

Final execution assessment: **PASS (26/26)**.

## 8. Terminal evidence

The following is the user-supplied execution transcript, reproduced with normalized line endings. The preceding sections are a compiled assessment, not additional raw execution output. Earlier execution figures and preconditions come from the previously reported results.

```text
--- FULL AUTOMATED REGRESSION ---
Found 26 test(s).
Creating test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...
Operations to perform:
  Synchronize unmigrated apps: allauth, django_icons, facebook, google, messages, staticfiles
  Apply all migrations: account, accounts, admin, auth, cart, contact, contenttypes, order, product, sessions, sites, socialaccount
Synchronizing apps without migrations:
  Creating tables...
    Running deferred SQL...
Running migrations:
  Applying contenttypes.0001_initial... OK
  Applying auth.0001_initial... OK
  Applying account.0001_initial... OK
  Applying account.0002_email_max_length... OK
  Applying account.0003_alter_emailaddress_create_unique_verified_email... OK
  Applying account.0004_alter_emailaddress_drop_unique_email... OK
  Applying account.0005_emailaddress_idx_upper_email... OK
  Applying account.0006_emailaddress_lower... OK
  Applying account.0007_emailaddress_idx_email... OK
  Applying account.0008_emailaddress_unique_primary_email_fixup... OK
  Applying account.0009_emailaddress_unique_primary_email... OK
  Applying contenttypes.0002_remove_content_type_name... OK
  Applying auth.0002_alter_permission_name_max_length... OK
  Applying auth.0003_alter_user_email_max_length... OK
  Applying auth.0004_alter_user_username_opts... OK
  Applying auth.0005_alter_user_last_login_null... OK
  Applying auth.0006_require_contenttypes_0002... OK
  Applying auth.0007_alter_validators_add_error_messages... OK
  Applying auth.0008_alter_user_username_max_length... OK
  Applying auth.0009_alter_user_last_name_max_length... OK
  Applying auth.0010_alter_group_name_max_length... OK
  Applying auth.0011_update_proxy_permissions... OK
  Applying auth.0012_alter_user_first_name_max_length... OK
  Applying accounts.0001_create_role_groups... OK
  Applying accounts.0002_profile... OK
  Applying accounts.0003_activate_pending_users... OK
  Applying admin.0001_initial... OK
  Applying admin.0002_logentry_remove_auto_add... OK
  Applying admin.0003_logentry_add_action_flag_choices... OK
  Applying cart.0001_cart_snapshot... OK
  Applying cart.0002_remindersettings... OK
  Applying cart.0003_seed_reminder_settings... OK
  Applying contact.0001_initial... OK
  Applying contact.0002_contact_reply... OK
  Applying product.0001_initial... OK
  Applying product.0002_review_guest_name... OK
  Applying product.0003_post... OK
  Applying order.0001_initial... OK
  Applying order.0002_order_status... OK
  Applying product.0004_rename_pizza_dish... OK
  Applying product.0005_delete_post... OK
  Applying product.0006_topping_dish_toppings... OK
  Applying product.0007_topping_price... OK
  Applying product.0008_topping_available... OK
  Applying order.0003_orderitem_toppings... OK
  Applying order.0004_remove_orderitem_toppings... OK
  Applying product.0009_remove_dish_toppings_delete_topping... OK
  Applying product.0010_topping_dish_toppings... OK
  Applying product.0011_dish_featured... OK
  Applying product.0012_heromessage... OK
  Applying product.0013_review_approved... OK
  Applying product.0014_category_order... OK
  Applying product.0015_section... OK
  Applying product.0016_section_default_subtitle... OK
  Applying product.0017_alter_section_options... OK
  Applying product.0018_section_eyebrow... OK
  Applying product.0019_rename_eyebrow_upper_title... OK
  Applying product.0020_add_pizza_hero_sections... OK
  Applying product.0021_set_pizza_hero_images... OK
  Applying product.0022_add_italiana_pizzas... OK
  Applying product.0023_beverage... OK
  Applying order.0005_orderitem_toppings... OK
  Applying order.0006_order_delivery_method_order_payment_method... OK
  Applying order.0007_alter_order_payment_method... OK
  Applying order.0008_orderitem_note... OK
  Applying order.0009_order_delivery_note_remove_orderitem_note... OK
  Applying order.0010_order_county_order_city... OK
  Applying order.0011_discount_code... OK
  Applying order.0012_order_discount_percent... OK
  Applying order.0013_orderitem_beverage_alter_orderitem_pizza... OK
  Applying order.0014_orderitem_size... OK
  Applying order.0015_order_stripe_checkout_session_id_and_more... OK
  Applying order.0016_order_email... OK
  Applying product.0024_dishsize... OK
  Applying product.0025_populate_dish_sizes... OK
  Applying product.0026_alter_dish_price_help_text... OK
  Applying product.0027_dishsize_available... OK
  Applying product.0028_favorite... OK
  Applying product.0029_producttype_category_product_type... OK
  Applying product.0030_seed_product_type... OK
  Applying product.0031_alter_category_product_type_notnull... OK
  Applying product.0032_producttype_has_sizes... OK
  Applying product.0033_seed_burgeri_no_sizes... OK
  Applying product.0034_alter_producttype_id_alter_section_id_and_more... OK
  Applying sessions.0001_initial... OK
  Applying sites.0001_initial... OK
  Applying sites.0002_alter_domain_unique... OK
  Applying socialaccount.0001_initial... OK
  Applying socialaccount.0002_token_max_lengths... OK
  Applying socialaccount.0003_extra_data_default_dict... OK
  Applying socialaccount.0004_app_provider_id_settings... OK
  Applying socialaccount.0005_socialtoken_nullable_app... OK
  Applying socialaccount.0006_alter_socialaccount_extra_data... OK
System check identified no issues (0 silenced).
test_at_pwd_012_recovery_missing_csrf_token (accounts.tests.PasswordResetCSRFTests.test_at_pwd_012_recovery_missing_csrf_token)
AT-PWD-012: Recovery POST without CSRF returns HTTP 403. ... ok
test_at_pwd_013_recovery_mismatched_csrf_token (accounts.tests.PasswordResetCSRFTests.test_at_pwd_013_recovery_mismatched_csrf_token)
AT-PWD-013: Recovery POST with incorrect CSRF returns 403. ... ok
test_at_pwd_014_confirmation_missing_csrf_token (accounts.tests.PasswordResetCSRFTests.test_at_pwd_014_confirmation_missing_csrf_token)
AT-PWD-014: Confirmation POST without CSRF returns 403. ... ok
test_at_pwd_015_confirmation_mismatched_csrf_token (accounts.tests.PasswordResetCSRFTests.test_at_pwd_015_confirmation_mismatched_csrf_token)
AT-PWD-015: Confirmation POST with incorrect CSRF returns 403. ... ok
test_at_pwd_001_recovery_form_accessibility (accounts.tests.PasswordResetTests.test_at_pwd_001_recovery_form_accessibility)
AT-PWD-001: The password recovery form is accessible. ... ok
test_at_pwd_002_registered_email_reset_request (accounts.tests.PasswordResetTests.test_at_pwd_002_registered_email_reset_request)
AT-PWD-002: A registered email receives a valid reset link. ... ok
test_at_pwd_003_unknown_email_reset_request (accounts.tests.PasswordResetTests.test_at_pwd_003_unknown_email_reset_request)
AT-PWD-003: Unknown emails receive a generic response. ... ok
test_at_pwd_004_successful_password_reset (accounts.tests.PasswordResetTests.test_at_pwd_004_successful_password_reset)
AT-PWD-004: A valid token permits a successful reset. ... ok
test_at_pwd_005_invalid_reset_token_rejection (accounts.tests.PasswordResetTests.test_at_pwd_005_invalid_reset_token_rejection)
AT-PWD-005: An invalid reset token cannot change a password. ... ok
test_at_pwd_006_previously_used_token_rejection (accounts.tests.PasswordResetTests.test_at_pwd_006_previously_used_token_rejection)
AT-PWD-006: A consumed reset token cannot be reused. ... ok
test_at_pwd_007_mismatched_password_rejection (accounts.tests.PasswordResetTests.test_at_pwd_007_mismatched_password_rejection)
AT-PWD-007: Different passwords are rejected. ... ok
test_at_pwd_008_empty_email_rejection (accounts.tests.PasswordResetTests.test_at_pwd_008_empty_email_rejection)
AT-PWD-008: An empty email is rejected. ... ok
test_at_pwd_009_invalid_email_format_rejection (accounts.tests.PasswordResetTests.test_at_pwd_009_invalid_email_format_rejection)
AT-PWD-009: An invalid email format is rejected. ... ok
test_at_pwd_010_weak_password_rejection (accounts.tests.PasswordResetTests.test_at_pwd_010_weak_password_rejection)
AT-PWD-010: Password validators reject a weak password. ... ok
test_at_pwd_011_expired_reset_token_rejection (accounts.tests.PasswordResetTests.test_at_pwd_011_expired_reset_token_rejection)
AT-PWD-011: An expired reset token is rejected. ... ok
test_anonymous_user_cannot_access_registered_users_order (order.tests.OrderAuthorizationTests.test_anonymous_user_cannot_access_registered_users_order) ... ok
test_guest_can_access_own_order (order.tests.OrderAuthorizationTests.test_guest_can_access_own_order) ... ok
test_guest_cannot_access_other_guests_order (order.tests.OrderAuthorizationTests.test_guest_cannot_access_other_guests_order) ... ok
test_guest_checkout_assigns_order_to_session (order.tests.OrderAuthorizationTests.test_guest_checkout_assigns_order_to_session) ... ok
test_user_can_access_own_order (order.tests.OrderAuthorizationTests.test_user_can_access_own_order) ... ok
test_user_can_confirm_payment_for_own_order (order.tests.OrderAuthorizationTests.test_user_can_confirm_payment_for_own_order) ... ok
test_user_can_initiate_payment_for_own_order (order.tests.OrderAuthorizationTests.test_user_can_initiate_payment_for_own_order) ... ok
test_user_cannot_access_nonexistent_order (order.tests.OrderAuthorizationTests.test_user_cannot_access_nonexistent_order) ... ok
test_user_cannot_access_other_users_order (order.tests.OrderAuthorizationTests.test_user_cannot_access_other_users_order) ... ok
test_user_cannot_access_other_users_payment_success (order.tests.OrderAuthorizationTests.test_user_cannot_access_other_users_payment_success) ... ok
test_user_cannot_initiate_payment_for_other_users_order (order.tests.OrderAuthorizationTests.test_user_cannot_initiate_payment_for_other_users_order) ... ok

----------------------------------------------------------------------
Ran 26 tests in 22.150s

OK
Destroying test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...

--- FULL REGRESSION EXIT CODE ---
0
```
