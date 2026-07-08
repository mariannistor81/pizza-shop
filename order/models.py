from django.db import models
from django.contrib.auth.models import User
from product.models import Pizza


class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='orders')
    full_name = models.CharField(max_length=150)
    phone = models.CharField(max_length=30)
    address = models.CharField(max_length=250)
    created_at = models.DateTimeField(auto_now_add=True)
    paid = models.BooleanField(default=False)

    class Status(models.TextChoices):
        PREGATIRE = 'pregatire', 'In pregatire'
        DRUM = 'drum', 'Pe drum'
        LIVRATA = 'livrata', 'Livrata'

    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PREGATIRE)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Comanda #{self.id} - {self.full_name}"

    def get_total_price(self):
        return sum(item.get_cost() for item in self.items.all())


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    pizza = models.ForeignKey(Pizza, on_delete=models.SET_NULL, null=True, related_name='order_items')
    price = models.DecimalField(max_digits=6, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.quantity} x {self.pizza}"

    def get_cost(self):
        return self.price * self.quantity
