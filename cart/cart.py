from decimal import Decimal
from product.models import Pizza

CART_SESSION_ID = 'cart'


class Cart:
    """
    Cos de cumparaturi salvat in sesiunea utilizatorului.
    Structura in sesiune: {'<pizza_id>': {'quantity': int, 'price': '12.50'}, ...}
    """

    def __init__(self, request):
        self.session = request.session
        cart = self.session.get(CART_SESSION_ID)
        if not cart:
            cart = self.session[CART_SESSION_ID] = {}
        self.cart = cart

    def save(self):
        self.session.modified = True

    def add(self, pizza, quantity=1, update_quantity=False):
        pizza_id = str(pizza.id)
        if pizza_id not in self.cart:
            self.cart[pizza_id] = {'quantity': 0, 'price': str(pizza.price)}

        if update_quantity:
            self.cart[pizza_id]['quantity'] = quantity
        else:
            self.cart[pizza_id]['quantity'] += quantity

        if self.cart[pizza_id]['quantity'] <= 0:
            self.remove(pizza)
        else:
            self.save()

    def remove(self, pizza):
        pizza_id = str(pizza.id)
        if pizza_id in self.cart:
            del self.cart[pizza_id]
            self.save()

    def clear(self):
        self.session[CART_SESSION_ID] = {}
        self.save()

    def __iter__(self):
        pizza_ids = self.cart.keys()
        pizzas = Pizza.objects.filter(id__in=pizza_ids)
        pizzas_by_id = {str(p.id): p for p in pizzas}

        for pizza_id, item in self.cart.items():
            if pizza_id not in pizzas_by_id:
                continue
            data = item.copy()
            data['pizza'] = pizzas_by_id[pizza_id]
            data['price'] = Decimal(data['price'])
            data['total_price'] = data['price'] * data['quantity']
            yield data

    def __len__(self):
        return sum(item['quantity'] for item in self.cart.values())

    def get_total_price(self):
        return sum(
            Decimal(item['price']) * item['quantity']
            for item in self.cart.values()
        )
