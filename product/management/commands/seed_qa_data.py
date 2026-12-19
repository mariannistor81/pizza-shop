
from datetime import timedelta
from decimal import Decimal
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone

from product.models import (
    ProductType,
    Category,
    Dish,
    DishSize,
    Topping,
    Beverage,
    Section,
)
from order.models import DiscountCode


class Command(BaseCommand):
    help = "Create reusable fictional QA test data."

    @transaction.atomic
    def handle(self, *args, **options):

        # Safety guard: never populate the development database.
        actual_db = Path(
            settings.DATABASES["default"]["NAME"]
        ).resolve()

        expected_db = (
            settings.BASE_DIR / "db_qa.sqlite3"
        ).resolve()

        if actual_db != expected_db:
            raise CommandError(
                "This command requires the isolated QA database."
            )

        if settings.SETTINGS_MODULE != "pizzashop.settings_qa":
            raise CommandError(
                "Use pizzashop.settings_qa."
            )

        # Product types
        pizza_type, _ = ProductType.objects.update_or_create(
            name="Pizza",
            defaults={"order": 1, "has_sizes": True},
        )

        burger_type, _ = ProductType.objects.update_or_create(
            name="Burgeri",
            defaults={"order": 2, "has_sizes": False},
        )

        platter_type, _ = ProductType.objects.update_or_create(
            name="Platouri",
            defaults={"order": 3, "has_sizes": False},
        )

        # Categories
        pizza_category, _ = Category.objects.update_or_create(
            product_type=pizza_type,
            name="Pizza clasica",
            defaults={"order": 1},
        )

        burger_category, _ = Category.objects.update_or_create(
            product_type=burger_type,
            name="Burgeri clasici",
            defaults={"order": 1},
        )

        platter_category, _ = Category.objects.update_or_create(
            product_type=platter_type,
            name="Platouri traditionale",
            defaults={"order": 1},
        )

        # Toppings
        mozzarella, _ = Topping.objects.update_or_create(
            name="Mozzarella",
            defaults={
                "price": Decimal("3.00"),
                "available": True,
            },
        )

        oregano, _ = Topping.objects.update_or_create(
            name="Oregano",
            defaults={
                "price": Decimal("2.50"),
                "available": True,
            },
        )

        # Beverages
        Beverage.objects.update_or_create(
            name="Coca-Cola 0.5L",
            defaults={
                "price": Decimal("7.00"),
                "available": True,
            },
        )

        Beverage.objects.update_or_create(
            name="Fanta 0.5L",
            defaults={
                "price": Decimal("7.00"),
                "available": True,
            },
        )

        Beverage.objects.update_or_create(
            name="Pepsi 2L",
            defaults={
                "price": Decimal("12.00"),
                "available": True,
            },
        )

        # Pizza fixtures
        pizzas = [
            {
                "name": "Margherita",
                "description": "Tomato sauce, mozzarella and basil.",
                "prices": ["22", "28", "35", "50"],
            },
            {
                "name": "Capriciosa",
                "description": "Tomato sauce, mozzarella, ham and mushrooms.",
                "prices": ["36", "45", "56", "81"],
            },
            {
                "name": "Diavola",
                "description": "Tomato sauce, mozzarella and spicy salami.",
                "prices": ["27", "34", "43", "61"],
            },
        ]

        size_codes = [
            DishSize.SMALL,
            DishSize.MEDIUM,
            DishSize.LARGE,
            DishSize.METRU,
        ]

        for item in pizzas:
            dish, _ = Dish.objects.update_or_create(
                category=pizza_category,
                name=item["name"],
                defaults={
                    "description": item["description"],
                    "price": Decimal(item["prices"][1]),
                    "available": True,
                    "featured": True,
                },
            )

            dish.toppings.set([mozzarella, oregano])

            for size, price in zip(size_codes, item["prices"]):
                DishSize.objects.update_or_create(
                    dish=dish,
                    size=size,
                    defaults={
                        "price": Decimal(price),
                        "available": True,
                    },
                )

        # Products without size selection
        single_price_products = [
            (
                burger_category,
                "Classic Burger",
                "Beef, cheese and vegetables.",
                "30.00",
            ),
            (
                platter_category,
                "Platou Festin Romanesc",
                "Traditional mixed platter.",
                "75.00",
            ),
        ]

        for category, name, description, price in single_price_products:
            dish, _ = Dish.objects.update_or_create(
                category=category,
                name=name,
                defaults={
                    "description": description,
                    "price": Decimal(price),
                    "available": True,
                    "featured": True,
                },
            )

            DishSize.objects.update_or_create(
                dish=dish,
                size=DishSize.MEDIUM,
                defaults={
                    "price": Decimal(price),
                    "available": True,
                },
            )

            dish.sizes.exclude(
                size=DishSize.MEDIUM
            ).update(available=False)

        # Homepage banner
        Section.objects.update_or_create(
            placement=Section.Placement.HERO,
            title="Pizzashop QA",
            defaults={
                "upper_title": "QA Testing Environment",
                "subtitle": "Fictional test data",
                "active": True,
                "order": 1,
            },
        )

        # Discount code fixtures
        now = timezone.now()

        discounts = [
            (
                "QA10",
                DiscountCode.DiscountType.PROCENT,
                "10.00",
                True,
                None,
            ),
            (
                "QA_FIXED15",
                DiscountCode.DiscountType.FIX,
                "15.00",
                True,
                None,
            ),
            (
                "QA_EXPIRED",
                DiscountCode.DiscountType.PROCENT,
                "10.00",
                True,
                now - timedelta(days=1),
            ),
            (
                "QA_INACTIVE",
                DiscountCode.DiscountType.PROCENT,
                "10.00",
                False,
                None,
            ),
        ]

        for code, discount_type, amount, active, valid_until in discounts:
            DiscountCode.objects.update_or_create(
                code=code,
                defaults={
                    "discount_type": discount_type,
                    "amount": Decimal(amount),
                    "active": active,
                    "valid_until": valid_until,
                },
            )

        self.stdout.write(
            self.style.SUCCESS(
                "QA test data created successfully."
            )
        )

        self.stdout.write(
            f"Product types: {ProductType.objects.count()}"
        )
        self.stdout.write(
            f"Categories: {Category.objects.count()}"
        )
        self.stdout.write(
            f"Products: {Dish.objects.count()}"
        )
        self.stdout.write(
            f"Available sizes: "
            f"{DishSize.objects.filter(available=True).count()}"
        )
        self.stdout.write(
            f"Toppings: {Topping.objects.count()}"
        )
        self.stdout.write(
            f"Beverages: {Beverage.objects.count()}"
        )
        self.stdout.write(
            f"Discount codes: {DiscountCode.objects.count()}"
        )
