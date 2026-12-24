
import re
from datetime import timedelta
from unittest.mock import patch
from urllib.parse import urlsplit

from django.conf import settings
from django.contrib.auth import get_user_model
from django.contrib.auth.tokens import default_token_generator
from django.contrib.sites.models import Site
from django.core import mail
from django.test import Client, TestCase, override_settings
from django.urls import resolve, reverse
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_encode


@override_settings(
    EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend",
    ALLOWED_HOSTS=["testserver"],
)
class PasswordResetTests(TestCase):
    """Regression tests for BUG-PIZZA-002 password recovery."""

    @classmethod
    def setUpTestData(cls):
        # Configure a deterministic domain in the isolated test database.
        Site.objects.update_or_create(
            pk=settings.SITE_ID,
            defaults={
                "domain": "testserver",
                "name": "Pizzashop Test",
            },
        )
        Site.objects.clear_cache()

        cls.original_password = "RegressionOriginal!2026"
        cls.new_password = "RegressionUpdated!2026"

        cls.user = get_user_model().objects.create_user(
            username="password_regression_user",
            email="password.regression@example.com",
            password=cls.original_password,
        )

    def setUp(self):
        self.reset_url = reverse("accounts:password_reset")
        self.done_url = reverse("accounts:password_reset_done")
        self.complete_url = reverse("accounts:password_reset_complete")
        self.uid = urlsafe_base64_encode(force_bytes(self.user.pk))

    def _confirmation_url(self, token):
        return reverse(
            "accounts:password_reset_confirm",
            kwargs={"uidb64": self.uid, "token": token},
        )

    def _open_valid_reset_form(self):
        # Exchange a valid reset token for the session-based reset URL.
        token = default_token_generator.make_token(self.user)

        self.assertTrue(
            default_token_generator.check_token(self.user, token)
        )

        response = self.client.get(self._confirmation_url(token))

        form_url = self._confirmation_url("set-password")

        self.assertRedirects(response, form_url)

        response = self.client.get(form_url)

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["validlink"])

        return token, form_url

    def _assert_password_unchanged(self, original_hash):
        self.user.refresh_from_db()

        self.assertEqual(self.user.password, original_hash)
        self.assertTrue(
            self.user.check_password(self.original_password)
        )

    def test_at_pwd_001_recovery_form_accessibility(self):
        """AT-PWD-001: The password recovery form is accessible."""
        response = self.client.get(self.reset_url)

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(
            response,
            "accounts/password_reset_form.html",
        )
        self.assertContains(response, 'name="email"')
        self.assertContains(response, 'name="csrfmiddlewaretoken"')

    def test_at_pwd_002_registered_email_reset_request(self):
        """AT-PWD-002: A registered email receives a valid reset link."""
        response = self.client.post(
            self.reset_url,
            {"email": self.user.email},
        )

        self.assertRedirects(response, self.done_url)
        self.assertEqual(len(mail.outbox), 1)

        message = mail.outbox[0]

        self.assertEqual(message.to, [self.user.email])
        self.assertEqual(
            message.subject,
            "Resetarea parolei - Pizzashop",
        )

        links = re.findall(r"https?://[^\s]+", message.body)

        self.assertEqual(len(links), 1)

        reset_link = urlsplit(links[0])

        self.assertEqual(reset_link.scheme, "http")
        self.assertEqual(reset_link.netloc, "testserver")

        match = resolve(reset_link.path)

        self.assertEqual(
            match.view_name,
            "accounts:password_reset_confirm",
        )
        self.assertEqual(match.kwargs["uidb64"], self.uid)
        self.assertTrue(
            default_token_generator.check_token(
                self.user,
                match.kwargs["token"],
            )
        )

        response = self.client.get(self.done_url)

        self.assertTemplateUsed(
            response,
            "accounts/password_reset_done.html",
        )

    def test_at_pwd_003_unknown_email_reset_request(self):
        """AT-PWD-003: Unknown emails receive a generic response."""
        unknown_email = "unknown.regression@example.com"

        self.assertFalse(
            get_user_model().objects.filter(
                email=unknown_email
            ).exists()
        )

        unknown_response = self.client.post(
            self.reset_url,
            {"email": unknown_email},
        )

        self.assertRedirects(unknown_response, self.done_url)
        self.assertEqual(len(mail.outbox), 0)

        unknown_confirmation = self.client.get(self.done_url)

        known_response = self.client.post(
            self.reset_url,
            {"email": self.user.email},
        )

        self.assertRedirects(known_response, self.done_url)
        self.assertEqual(len(mail.outbox), 1)

        known_confirmation = self.client.get(self.done_url)

        self.assertEqual(unknown_confirmation.status_code, 200)
        self.assertEqual(known_confirmation.status_code, 200)
        self.assertTemplateUsed(
            unknown_confirmation,
            "accounts/password_reset_done.html",
        )
        self.assertTemplateUsed(
            known_confirmation,
            "accounts/password_reset_done.html",
        )
        self.assertEqual(
            unknown_confirmation.context["title"],
            known_confirmation.context["title"],
        )
        self.assertContains(
            unknown_confirmation,
            "Daca exista un cont eligibil",
        )
        self.assertContains(
            known_confirmation,
            "Daca exista un cont eligibil",
        )

    def test_at_pwd_004_successful_password_reset(self):
        """AT-PWD-004: A valid token permits a successful reset."""
        original_hash = self.user.password
        token, form_url = self._open_valid_reset_form()

        response = self.client.post(
            form_url,
            {
                "new_password1": self.new_password,
                "new_password2": self.new_password,
            },
        )

        self.assertRedirects(response, self.complete_url)

        self.user.refresh_from_db()

        self.assertNotEqual(self.user.password, original_hash)
        self.assertTrue(
            self.user.check_password(self.new_password)
        )
        self.assertFalse(
            self.user.check_password(self.original_password)
        )
        self.assertFalse(
            default_token_generator.check_token(self.user, token)
        )

        response = self.client.get(self.complete_url)

        self.assertTemplateUsed(
            response,
            "accounts/password_reset_complete.html",
        )

        self.assertFalse(
            self.client.login(
                username=self.user.username,
                password=self.original_password,
            )
        )
        self.assertTrue(
            self.client.login(
                username=self.user.username,
                password=self.new_password,
            )
        )

    def test_at_pwd_005_invalid_reset_token_rejection(self):
        """AT-PWD-005: An invalid reset token cannot change a password."""
        original_hash = self.user.password

        token = default_token_generator.make_token(self.user)

        replacement = "a" if token[-1] != "a" else "b"
        invalid_token = token[:-1] + replacement

        self.assertFalse(
            default_token_generator.check_token(
                self.user,
                invalid_token,
            )
        )

        response = self.client.get(
            self._confirmation_url(invalid_token)
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.context["validlink"])
        self.assertNotContains(response, 'name="new_password1"')

        self._assert_password_unchanged(original_hash)

        self.assertTrue(
            default_token_generator.check_token(self.user, token)
        )

    def test_at_pwd_006_previously_used_token_rejection(self):
        """AT-PWD-006: A consumed reset token cannot be reused."""
        token, form_url = self._open_valid_reset_form()

        response = self.client.post(
            form_url,
            {
                "new_password1": self.new_password,
                "new_password2": self.new_password,
            },
        )

        self.assertRedirects(response, self.complete_url)

        self.user.refresh_from_db()
        updated_hash = self.user.password

        self.assertFalse(
            default_token_generator.check_token(self.user, token)
        )

        independent_client = Client()

        response = independent_client.get(
            self._confirmation_url(token)
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.context["validlink"])
        self.assertNotContains(response, 'name="new_password1"')

        self.user.refresh_from_db()

        self.assertEqual(self.user.password, updated_hash)
        self.assertTrue(
            self.user.check_password(self.new_password)
        )

    def test_at_pwd_007_mismatched_password_rejection(self):
        """AT-PWD-007: Different passwords are rejected."""
        original_hash = self.user.password
        token, form_url = self._open_valid_reset_form()

        response = self.client.post(
            form_url,
            {
                "new_password1": self.new_password,
                "new_password2": "DifferentPassword!2026",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["validlink"])

        errors = response.context["form"].errors.as_data()

        self.assertIn("new_password2", errors)
        self.assertIn(
            "password_mismatch",
            [error.code for error in errors["new_password2"]],
        )

        self._assert_password_unchanged(original_hash)

        self.assertTrue(
            default_token_generator.check_token(self.user, token)
        )

    def test_at_pwd_008_empty_email_rejection(self):
        """AT-PWD-008: An empty email is rejected."""
        response = self.client.post(
            self.reset_url,
            {"email": ""},
        )

        self.assertEqual(response.status_code, 200)

        errors = response.context["form"].errors.as_data()

        self.assertIn("email", errors)
        self.assertIn(
            "required",
            [error.code for error in errors["email"]],
        )
        self.assertEqual(len(mail.outbox), 0)

    def test_at_pwd_009_invalid_email_format_rejection(self):
        """AT-PWD-009: An invalid email format is rejected."""
        response = self.client.post(
            self.reset_url,
            {"email": "invalid-email"},
        )

        self.assertEqual(response.status_code, 200)

        errors = response.context["form"].errors.as_data()

        self.assertIn("email", errors)
        self.assertIn(
            "invalid",
            [error.code for error in errors["email"]],
        )
        self.assertEqual(len(mail.outbox), 0)

    def test_at_pwd_010_weak_password_rejection(self):
        """AT-PWD-010: Password validators reject a weak password."""
        original_hash = self.user.password
        token, form_url = self._open_valid_reset_form()

        response = self.client.post(
            form_url,
            {
                "new_password1": "12345",
                "new_password2": "12345",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["validlink"])

        errors = response.context["form"].errors.as_data()

        self.assertIn("new_password2", errors)

        error_codes = {
            error.code for error in errors["new_password2"]
        }

        self.assertTrue(
            {
                "password_too_short",
                "password_too_common",
                "password_entirely_numeric",
            }.issubset(error_codes)
        )

        self._assert_password_unchanged(original_hash)

        self.assertFalse(self.user.check_password("12345"))
        self.assertTrue(
            default_token_generator.check_token(self.user, token)
        )

    def test_at_pwd_011_expired_reset_token_rejection(self):
        """AT-PWD-011: An expired reset token is rejected."""
        original_hash = self.user.password

        issued_at = (
            default_token_generator._now()
            - timedelta(
                seconds=settings.PASSWORD_RESET_TIMEOUT + 60
            )
        )

        # Generate a token using a controlled historical timestamp.
        with patch.object(
            default_token_generator,
            "_now",
            return_value=issued_at,
        ):
            token = default_token_generator.make_token(self.user)

            self.assertTrue(
                default_token_generator.check_token(self.user, token)
            )

        self.assertFalse(
            default_token_generator.check_token(self.user, token)
        )

        response = self.client.get(self._confirmation_url(token))

        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.context["validlink"])
        self.assertNotContains(response, 'name="new_password1"')

        self._assert_password_unchanged(original_hash)


@override_settings(
    EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend",
    ALLOWED_HOSTS=["testserver"],
)
class PasswordResetCSRFTests(TestCase):
    """CSRF regression tests for BUG-PIZZA-002."""

    @classmethod
    def setUpTestData(cls):
        Site.objects.update_or_create(
            pk=settings.SITE_ID,
            defaults={
                "domain": "testserver",
                "name": "Pizzashop Test",
            },
        )
        Site.objects.clear_cache()

        cls.original_password = "CsrfOriginal!2026"
        cls.candidate_password = "CsrfCandidate!2026"

        cls.user = get_user_model().objects.create_user(
            username="csrf_regression_user",
            email="csrf.regression@example.com",
            password=cls.original_password,
        )

    def setUp(self):
        # Enable real CSRF middleware checks for the test client.
        self.client = Client(enforce_csrf_checks=True)

        self.reset_url = reverse("accounts:password_reset")
        self.cookie_name = settings.CSRF_COOKIE_NAME
        self.uid = urlsafe_base64_encode(force_bytes(self.user.pk))
        self.original_hash = self.user.password
        self.original_last_login = self.user.last_login

    def _invalid_csrf_token(self):
        self.assertIn(self.cookie_name, self.client.cookies)

        cookie_value = self.client.cookies[self.cookie_name].value

        replacement = "A" if cookie_value[0] != "A" else "B"
        invalid_token = replacement + cookie_value[1:]

        self.assertNotEqual(invalid_token, cookie_value)

        return invalid_token

    def _open_recovery_form(self):
        response = self.client.get(self.reset_url)

        self.assertEqual(response.status_code, 200)
        self.assertIn(self.cookie_name, self.client.cookies)

    def _open_confirmation_form(self):
        token = default_token_generator.make_token(self.user)

        self.assertTrue(
            default_token_generator.check_token(self.user, token)
        )

        url = reverse(
            "accounts:password_reset_confirm",
            kwargs={"uidb64": self.uid, "token": token},
        )

        form_url = reverse(
            "accounts:password_reset_confirm",
            kwargs={
                "uidb64": self.uid,
                "token": "set-password",
            },
        )

        response = self.client.get(url)

        self.assertRedirects(response, form_url)

        response = self.client.get(form_url)

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["validlink"])
        self.assertIn(self.cookie_name, self.client.cookies)

        return token, form_url

    def _assert_account_integrity(self):
        self.user.refresh_from_db()

        self.assertEqual(self.user.password, self.original_hash)
        self.assertEqual(
            self.user.last_login,
            self.original_last_login,
        )
        self.assertTrue(self.user.is_active)
        self.assertTrue(self.user.has_usable_password())
        self.assertTrue(
            self.user.check_password(self.original_password)
        )
        self.assertFalse(
            self.user.check_password(self.candidate_password)
        )
        self.assertEqual(len(mail.outbox), 0)

    def test_at_pwd_012_recovery_missing_csrf_token(self):
        """AT-PWD-012: Recovery POST without CSRF returns HTTP 403."""
        self._open_recovery_form()

        response = self.client.post(
            self.reset_url,
            {"email": self.user.email},
        )

        self.assertEqual(response.status_code, 403)
        self._assert_account_integrity()

    def test_at_pwd_013_recovery_mismatched_csrf_token(self):
        """AT-PWD-013: Recovery POST with incorrect CSRF returns 403."""
        self._open_recovery_form()

        response = self.client.post(
            self.reset_url,
            {
                "email": self.user.email,
                "csrfmiddlewaretoken": self._invalid_csrf_token(),
            },
        )

        self.assertEqual(response.status_code, 403)
        self._assert_account_integrity()

    def test_at_pwd_014_confirmation_missing_csrf_token(self):
        """AT-PWD-014: Confirmation POST without CSRF returns 403."""
        token, form_url = self._open_confirmation_form()

        response = self.client.post(
            form_url,
            {
                "new_password1": self.candidate_password,
                "new_password2": self.candidate_password,
            },
        )

        self.assertEqual(response.status_code, 403)
        self._assert_account_integrity()

        self.assertTrue(
            default_token_generator.check_token(self.user, token)
        )

    def test_at_pwd_015_confirmation_mismatched_csrf_token(self):
        """AT-PWD-015: Confirmation POST with incorrect CSRF returns 403."""
        token, form_url = self._open_confirmation_form()

        response = self.client.post(
            form_url,
            {
                "new_password1": self.candidate_password,
                "new_password2": self.candidate_password,
                "csrfmiddlewaretoken": self._invalid_csrf_token(),
            },
        )

        self.assertEqual(response.status_code, 403)
        self._assert_account_integrity()

        self.assertTrue(
            default_token_generator.check_token(self.user, token)
        )
