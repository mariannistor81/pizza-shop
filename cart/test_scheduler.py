"""Offline regression for safe scheduler failure reporting."""
from types import SimpleNamespace
from unittest.mock import patch

from django.test import SimpleTestCase

from cart import scheduler


class StopLoop(Exception):
    """Stop the infinite scheduler loop after one iteration."""


class ReminderSchedulerFailureTests(SimpleTestCase):
    def run_iteration(self, reminder_failure=None, interval_failure=None):
        with patch("cart.reminders.send_abandoned_cart_reminders", side_effect=reminder_failure) as send:
            with patch("cart.models.ReminderSettings.get_solo") as settings:
                settings.side_effect = interval_failure
                settings.return_value = SimpleNamespace(check_interval_minutes=2)
                with patch("django.db.close_old_connections") as close:
                    with patch("cart.scheduler.time.sleep", side_effect=StopLoop) as sleep:
                        with self.assertRaises(StopLoop):
                            scheduler._loop()
                        send.assert_called_once_with()
                        settings.assert_called_once_with()
                        close.assert_called_once_with()
                        sleep.assert_called_once_with(900 if interval_failure else 120)

    def test_reminder_failure_logged_and_loop_continues(self):
        with self.assertLogs("cart.scheduler", level="WARNING") as logs:
            self.run_iteration(reminder_failure=RuntimeError("fictional private details"))
        self.assertEqual(logs.output, [
            "WARNING:cart.scheduler:Abandoned cart reminder processing failed."
        ])
        self.assertNotIn("fictional private details", "\n".join(logs.output))

    def test_interval_failure_uses_logged_fallback(self):
        with self.assertLogs("cart.scheduler", level="WARNING") as logs:
            self.run_iteration(interval_failure=RuntimeError("fictional private details"))
        self.assertEqual(logs.output, [
            "WARNING:cart.scheduler:Reminder interval unavailable; using fallback."
        ])

    def test_successful_iteration_no_warning(self):
        with self.assertNoLogs("cart.scheduler", level="WARNING"):
            self.run_iteration()
