"""Offline regression for notification failure reporting and contact flow."""
from types import SimpleNamespace
from unittest.mock import patch

from django.http import HttpResponseRedirect
from django.test import RequestFactory, SimpleTestCase

from contact import views


class ContactNotificationTests(SimpleTestCase):
    def setUp(self):
        self.contact = SimpleNamespace(
            name="Fictional Customer", email="fictional@example.invalid",
            subject="Fictional subject", message="Fictional private message",
        )
        self.owner = "owner@example.invalid"

    @patch("contact.views.EmailMessage")
    @patch("contact.views._get_owner_email")
    def test_smtp_exception_is_logged_without_private_details(self, get_owner, email):
        get_owner.return_value = self.owner
        email.return_value.send.side_effect = RuntimeError("fictional private SMTP error")
        with self.assertLogs("contact.views", level="WARNING") as logs:
            views._notify_owner(self.contact)
        self.assertEqual(logs.output, [
            "WARNING:contact.views:Contact notification failed."
        ])
        email.return_value.send.assert_called_once_with(fail_silently=False)

    @patch("contact.views.EmailMessage")
    @patch("contact.views._get_owner_email")
    def test_zero_deliveries_are_logged(self, get_owner, email):
        get_owner.return_value = self.owner
        email.return_value.send.return_value = 0
        with self.assertLogs("contact.views", level="WARNING") as logs:
            views._notify_owner(self.contact)
        self.assertEqual(logs.output, [
            "WARNING:contact.views:Contact notification was not delivered."
        ])
        email.return_value.send.assert_called_once_with(fail_silently=False)

    @patch("contact.views.EmailMessage")
    @patch("contact.views._get_owner_email")
    def test_successful_delivery_does_not_log_warning(self, get_owner, email):
        get_owner.return_value = self.owner
        email.return_value.send.return_value = 1
        with self.assertNoLogs("contact.views", level="WARNING"):
            views._notify_owner(self.contact)
        email.return_value.send.assert_called_once_with(fail_silently=False)

    @patch("contact.views.EmailMessage")
    @patch("contact.views._get_owner_email")
    def test_missing_recipient_is_logged_without_send(self, get_owner, email):
        get_owner.return_value = ""
        with self.assertLogs("contact.views", level="WARNING") as logs:
            views._notify_owner(self.contact)
        self.assertEqual(logs.output, [
            "WARNING:contact.views:Contact notification skipped: no recipient configured."
        ])
        email.assert_not_called()

    @patch("contact.views.redirect")
    @patch("contact.views.messages.success")
    @patch("contact.views.ContactForm")
    @patch("contact.views.EmailMessage")
    @patch("contact.views._get_owner_email")
    def test_contact_save_flow_survives_notification_error(self, get_owner, email, form, success, redirect):
        get_owner.return_value = self.owner
        email.return_value.send.side_effect = RuntimeError("fictional private SMTP error")
        form.return_value.is_valid.return_value = True
        form.return_value.save.return_value = self.contact
        redirect.return_value = HttpResponseRedirect("/fictional-contact/")
        request = RequestFactory().post("/fictional-contact/", {"name": "Fictional Customer"})
        with self.assertLogs("contact.views", level="WARNING") as logs:
            response = views.contact_form(request)
        self.assertEqual(logs.output, ["WARNING:contact.views:Contact notification failed."])
        form.return_value.save.assert_called_once_with()
        email.return_value.send.assert_called_once_with(fail_silently=False)
        success.assert_called_once()
        redirect.assert_called_once()
        self.assertEqual(response.status_code, 302)
