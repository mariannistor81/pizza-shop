from decimal import Decimal
from product.models import Dish, Topping

CART_SESSION_ID = 'cart'
CART_NOTE_SESSION_ID = 'cart_delivery_note'


def make_item_key(pizza_id, topping_ids):
    """
    Fiecare combinatie unica de (pizza, toppinguri alese) e o linie separata in cos,
    ca sa poti comanda aceeasi pizza de mai multe ori, cu toppinguri diferite.
    """
    sorted_ids = sorted(int(t) for t in topping_ids)
    suffix = '-'.join(str(t) for t in sorted_ids)
    return f"{pizza_id}_{suffix}"


class Cart:
    """
    Cos de cumparaturi salvat in sesiunea utilizatorului.
    Structura in sesiune:
    {
      '<item_key>': {
          'pizza_id': int,
          'topping_ids': [int, ...],
          'quantity': int,
          'unit_price': '12.50',
      },
      ...
    }
    Mentiunile finale de livrare (pentru toata comanda, nu per produs) se tin separat,
    sub cheia CART_NOTE_SESSION_ID.
    """

    def __init__(self, request):
        self.session = request.session
        cart = self.session.get(CART_SESSION_ID)
        if not cart:
            cart = self.session[CART_SESSION_ID] = {}
        self.cart = cart

    def save(self):
        self.session.modified = True

    def add(self, pizza, topping_ids=None, quantity=1, update_quantity=False):
        topping_ids = topping_ids or []
        toppings = Topping.objects.filter(id__in=topping_ids, dishes=pizza, available=True)
        unit_price = pizza.price + sum((t.price for t in toppings), Decimal('0'))

        key = make_item_key(pizza.id, [t.id for t in toppings])

        if key not in self.cart:
            self.cart[key] = {
                'pizza_id': pizza.id,
                'topping_ids': [t.id for t in toppings],
                'quantity': 0,
                'unit_price': str(unit_price),
            }

        if update_quantity:
            self.cart[key]['quantity'] = quantity
        else:
            self.cart[key]['quantity'] += quantity

        if self.cart[key]['quantity'] <= 0:
            self.remove(key)
        else:
            self.save()

        return key

    def remove(self, key):
        if key in self.cart:
            del self.cart[key]
            self.save()

    def clear(self):
        self.session[CART_SESSION_ID] = {}
        self.session[CART_NOTE_SESSION_ID] = ''
        self.save()

    def get_delivery_note(self):
        return self.session.get(CART_NOTE_SESSION_ID, '')

    def set_delivery_note(self, note):
        self.session[CART_NOTE_SESSION_ID] = note.strip()[:300]
        self.save()

    def __iter__(self):
        pizza_ids = {item['pizza_id'] for item in self.cart.values()}
        pizzas_by_id = {p.id: p for p in Dish.objects.filter(id__in=pizza_ids)}

        all_topping_ids = {tid for item in self.cart.values() for tid in item['topping_ids']}
        toppings_by_id = {t.id: t for t in Topping.objects.filter(id__in=all_topping_ids)}

        for key, item in self.cart.items():
            pizza = pizzas_by_id.get(item['pizza_id'])
            if not pizza:
                continue
            toppings = [toppings_by_id[tid] for tid in item['topping_ids'] if tid in toppings_by_id]
            unit_price = Decimal(item['unit_price'])
            yield {
                'key': key,
                'pizza': pizza,
                'toppings': toppings,
                'quantity': item['quantity'],
                'unit_price': unit_price,
                'total_price': unit_price * item['quantity'],
            }

    def __len__(self):
        return sum(item['quantity'] for item in self.cart.values())

    def get_total_price(self):
        return sum(
            Decimal(item['unit_price']) * item['quantity']
            for item in self.cart.values()
        )
