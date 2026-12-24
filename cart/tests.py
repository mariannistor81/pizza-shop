from datetime import timedelta
from decimal import Decimal

from django.test import Client, TestCase
from django.urls import reverse
from django.utils import timezone

from cart.cart import (
    CART_SESSION_ID,
    CART_NOTE_SESSION_ID,
    CART_DISCOUNT_SESSION_ID,
)
from order.models import DiscountCode
from product.models import Beverage


class DiscountTestData:
    @classmethod
    def setUpTestData(cls):
        cls.product = Beverage.objects.create(
            name="QA Product A",
            price=Decimal("50.00"),
            available=True,
        )
        cls.second = Beverage.objects.create(
            name="QA Product B",
            price=Decimal("20.00"),
            available=True,
        )

        cls.percent = DiscountCode.objects.create(
            code="QA10",
            discount_type="procent",
            amount=Decimal("10.00"),
        )
        cls.fixed = DiscountCode.objects.create(
            code="QAFIX80",
            discount_type="fix",
            amount=Decimal("80.00"),
        )
        cls.inactive = DiscountCode.objects.create(
            code="QAINACTIVE",
            discount_type="procent",
            amount=Decimal("20.00"),
            active=False,
        )
        cls.expired = DiscountCode.objects.create(
            code="QAEXPIRED",
            discount_type="procent",
            amount=Decimal("20.00"),
            valid_until=timezone.now() - timedelta(days=1),
        )

    def setUp(self):
        self.detail_url = reverse("cart:cart_detail")
        self.apply_url = reverse("cart:cart_apply_discount")
        self.remove_url = reverse("cart:cart_remove_discount")
        self.key = f"bev_{self.product.pk}"
        self.second_key = f"bev_{self.second.pk}"
        self.seed_cart(self.client)

    def seed_cart(self, client, include_second=False):
        # Seed deterministic cart contents in the test session.
        session = client.session
        items = {
            self.key: {
                "kind": "beverage",
                "beverage_id": self.product.pk,
                "quantity": 2,
                "unit_price": "50.00",
            },
        }

        if include_second:
            items[self.second_key] = {
                "kind": "beverage",
                "beverage_id": self.second.pk,
                "quantity": 1,
                "unit_price": "20.00",
            }

        session[CART_SESSION_ID] = items
        session[CART_NOTE_SESSION_ID] = "QA delivery note"
        session[CART_DISCOUNT_SESSION_ID] = ""
        session.save()

    def apply_code(self, code, client=None):
        client = client or self.client
        response = client.post(
            self.apply_url,
            {"code": code},
            HTTP_X_REQUESTED_WITH="XMLHttpRequest",
        )
        self.assertEqual(response.status_code, 200)
        return response.json()

    def assert_totals(self, subtotal, discount, total):
        response = self.client.get(self.detail_url)
        self.assertEqual(response.status_code, 200)
        cart = response.context["cart"]

        self.assertEqual(
            cart.get_total_price(), Decimal(subtotal)
        )
        self.assertEqual(
            cart.get_discount()[1], Decimal(discount)
        )
        self.assertEqual(
            cart.get_final_total(), Decimal(total)
        )

    def assert_code(self, expected, client=None):
        client = client or self.client
        self.assertEqual(
            client.session.get(CART_DISCOUNT_SESSION_ID, ""),
            expected,
        )


class CartDiscountTests(DiscountTestData, TestCase):

    def test_at_disc_001_valid_percentage_discount(self):
        result = self.apply_code("QA10")
        self.assertTrue(result["success"])
        self.assert_code("QA10")
        self.assert_totals("100.00", "10.00", "90.00")

    def test_at_disc_002_valid_fixed_discount(self):
        result = self.apply_code("QAFIX80")
        self.assertTrue(result["success"])
        self.assert_code("QAFIX80")
        self.assert_totals("100.00", "80.00", "20.00")

    def test_at_disc_003_repeated_application(self):
        self.assertTrue(self.apply_code("QA10")["success"])
        self.assertTrue(self.apply_code("QA10")["success"])
        self.assert_code("QA10")
        self.assert_totals("100.00", "10.00", "90.00")

    def test_at_disc_004_explicit_removal(self):
        self.apply_code("QA10")
        response = self.client.post(self.remove_url)

        self.assertRedirects(response, self.detail_url)
        self.assert_code("")
        self.assert_totals("100.00", "0.00", "100.00")

    def test_at_disc_005_removal_preserves_cart_and_note(self):
        self.apply_code("QA10")
        before = self.client.session[CART_SESSION_ID]

        response = self.client.post(self.remove_url)
        self.assertRedirects(response, self.detail_url)

        self.assertEqual(
            self.client.session[CART_SESSION_ID], before
        )
        self.assertEqual(
            self.client.session[CART_NOTE_SESSION_ID],
            "QA delivery note",
        )
        self.assert_code("")

    def test_at_disc_006_valid_replacement(self):
        self.apply_code("QA10")
        result = self.apply_code("QAFIX80")

        self.assertTrue(result["success"])
        self.assert_code("QAFIX80")
        self.assert_totals("100.00", "80.00", "20.00")

    def test_at_disc_007_unknown_replacement(self):
        self.apply_code("QA10")
        result = self.apply_code("UNKNOWN")

        self.assertFalse(result["success"])
        self.assert_code("QA10")
        self.assert_totals("100.00", "10.00", "90.00")

    def test_at_disc_008_inactive_replacement(self):
        self.apply_code("QA10")
        result = self.apply_code("QAINACTIVE")

        self.assertFalse(result["success"])
        self.assert_code("QA10")
        self.assert_totals("100.00", "10.00", "90.00")

    def test_at_disc_009_expired_replacement(self):
        self.apply_code("QA10")
        result = self.apply_code("QAEXPIRED")

        self.assertFalse(result["success"])
        self.assert_code("QA10")
        self.assert_totals("100.00", "10.00", "90.00")

    def test_at_disc_010_empty_replacement(self):
        self.apply_code("QA10")
        result = self.apply_code("   ")

        self.assertFalse(result["success"])
        self.assert_code("QA10")
        self.assert_totals("100.00", "10.00", "90.00")

    def test_at_disc_011_last_product_removal(self):
        self.apply_code("QA10")
        url = reverse("cart:cart_remove", args=[self.key])

        response = self.client.post(url)
        self.assertRedirects(response, self.detail_url)

        self.assertEqual(
            self.client.session[CART_SESSION_ID], {}
        )
        self.assert_code("")
        self.assert_totals("0.00", "0.00", "0.00")

    def test_at_disc_012_quantity_updated_to_zero(self):
        self.apply_code("QA10")
        url = reverse("cart:cart_update", args=[self.key])

        response = self.client.post(url, {"quantity": 0})
        self.assertRedirects(response, self.detail_url)

        self.assertEqual(
            self.client.session[CART_SESSION_ID], {}
        )
        self.assert_code("")

    def test_at_disc_013_partial_product_removal(self):
        self.seed_cart(self.client, include_second=True)
        self.apply_code("QA10")

        url = reverse(
            "cart:cart_remove", args=[self.second_key]
        )
        response = self.client.post(url)

        self.assertRedirects(response, self.detail_url)
        self.assert_code("QA10")
        self.assert_totals("100.00", "10.00", "90.00")

    def test_at_disc_014_empty_cart_application(self):
        session = self.client.session
        session[CART_SESSION_ID] = {}
        session.save()

        result = self.apply_code("QA10")

        self.assertFalse(result["success"])
        self.assert_code("")

    def test_at_disc_015_session_isolation(self):
        other = Client()
        self.seed_cart(other)

        self.apply_code("QA10")
        self.apply_code("QAFIX80", client=other)

        self.client.post(self.remove_url)

        self.assert_code("")
        self.assert_code("QAFIX80", client=other)

        self.apply_code("QA10")
        self.assert_code("QAFIX80", client=other)

    def test_at_disc_016_get_removal_rejected(self):
        self.apply_code("QA10")
        response = self.client.get(self.remove_url)

        self.assertEqual(response.status_code, 405)
        self.assert_code("QA10")

    def test_at_disc_017_discount_controls_visible(self):
        response = self.client.get(self.detail_url)

        self.assertContains(response, self.apply_url)
        self.assertNotContains(response, self.remove_url)

        self.apply_code("QA10")
        response = self.client.get(self.detail_url)

        self.assertContains(response, self.apply_url)
        self.assertContains(response, self.remove_url)
        self.assertContains(response, "Schimba codul")
        self.assertContains(response, "Elimina codul")

    def test_at_disc_018_ajax_quantity_recalculation(self):
        self.apply_code("QAFIX80")
        url = reverse("cart:cart_update", args=[self.key])

        response = self.client.post(
            url,
            {"quantity": 1},
            HTTP_X_REQUESTED_WITH="XMLHttpRequest",
        )

        self.assertEqual(response.status_code, 200)
        data = response.json()

        self.assertEqual(data["discount_amount"], "50.00")
        self.assertEqual(data["total"], "0.00")
        self.assertEqual(data["count"], 1)
        self.assert_code("QAFIX80")

    def test_at_disc_019_ajax_removal_recalculation(self):
        self.seed_cart(self.client, include_second=True)
        self.apply_code("QAFIX80")

        url = reverse("cart:cart_remove", args=[self.key])
        response = self.client.post(
            url,
            HTTP_X_REQUESTED_WITH="XMLHttpRequest",
        )

        self.assertEqual(response.status_code, 200)
        data = response.json()

        self.assertEqual(data["discount_amount"], "20.00")
        self.assertEqual(data["total"], "0.00")
        self.assertEqual(data["count"], 1)
        self.assert_code("QAFIX80")

    def test_at_disc_020_checkout_after_removal(self):
        self.apply_code("QA10")
        checkout_url = reverse("order:order_create")

        before = self.client.get(checkout_url)
        self.assertEqual(before.status_code, 200)
        self.assertEqual(
            before.context["discount_amount"],
            Decimal("10.00"),
        )
        self.assertEqual(
            before.context["cart"].get_final_total(),
            Decimal("90.00"),
        )

        self.client.post(self.remove_url)

        after = self.client.get(checkout_url)
        self.assertEqual(after.status_code, 200)
        self.assertEqual(
            after.context["discount_amount"],
            Decimal("0.00"),
        )
        self.assertEqual(
            after.context["cart"].get_final_total(),
            Decimal("100.00"),
        )


class CartDiscountCSRFTests(DiscountTestData, TestCase):

    def setUp(self):
        super().setUp()

        self.client = Client(enforce_csrf_checks=True)
        self.seed_cart(self.client)

        response = self.client.get(self.detail_url)
        self.assertEqual(response.status_code, 200)

        from django.conf import settings

        self.token = self.client.cookies[
            settings.CSRF_COOKIE_NAME
        ].value

        response = self.client.post(
            self.apply_url,
            {
                "code": "QA10",
                "csrfmiddlewaretoken": self.token,
            },
        )

        self.assertRedirects(response, self.detail_url)
        self.assert_code("QA10")

    def test_at_disc_021_missing_removal_csrf_token(self):
        response = self.client.post(self.remove_url)

        self.assertEqual(response.status_code, 403)
        self.assert_code("QA10")
        self.assert_totals("100.00", "10.00", "90.00")

    def test_at_disc_022_mismatched_removal_csrf_token(self):
        replacement = "A" if self.token[0] != "A" else "B"
        invalid_token = replacement + self.token[1:]

        response = self.client.post(
            self.remove_url,
            {"csrfmiddlewaretoken": invalid_token},
        )

        self.assertEqual(response.status_code, 403)
        self.assert_code("QA10")

    def test_at_disc_023_valid_removal_csrf_token(self):
        response = self.client.post(
            self.remove_url,
            {"csrfmiddlewaretoken": self.token},
        )

        self.assertRedirects(response, self.detail_url)
        self.assert_code("")
        self.assert_totals("100.00", "0.00", "100.00")

    def test_at_disc_024_missing_replacement_csrf_token(self):
        response = self.client.post(
            self.apply_url,
            {"code": "QAFIX80"},
        )

        self.assertEqual(response.status_code, 403)
        self.assert_code("QA10")
        self.assert_totals("100.00", "10.00", "90.00")
