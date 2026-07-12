# Pizzashop — proiect Django

## Cum rulezi proiectul local

```bash
cd pizzashop
python -m venv venv
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate
pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Apoi deschide http://127.0.0.1:8000/

**Notă**: arhivele primite de acum înainte NU includ `db.sqlite3` — trebuie să rulezi `migrate` ca să-ți creezi baza de date locală, și `createsuperuser` ca să ai cont de admin. Așa nu se mai suprascrie baza ta de date locală (cu contul tău, comenzile tale) de fiecare dată când primești un update de cod.

## Cont de admin

```bash
python manage.py createsuperuser
```

apoi intră pe http://127.0.0.1:8000/admin/

## Structura aplicațiilor

### `product` — meniul
- **Modele**: `Category`, `Dish`, `Review`
- **Pagini**: `/meniu/` (listă produse), `/meniu/pizza/<id>/` (detaliu + recenzii)
- Poți lăsa o recenzie (nume + notă 1-5 + comentariu) direct din pagina de detaliu, cu sau fără cont.

### `cart` — coșul de cumpărături
- Fără model în DB — coșul e ținut în **sesiunea** utilizatorului (`cart/cart.py`).
- **Pagini**: `/cart/` (vezi coșul) — actualizare automată (AJAX) la schimbarea cantității sau ștergere, fără reload de pagină.

### `order` — comanda / checkout
- **Modele**: `Order` (nume, telefon, adresă, dată, `paid`, `status`: în pregătire / pe drum / livrată), `OrderItem` (produs, preț, cantitate)
- **Pagini**: `/order/create/` (formular de livrare, pornind din coș), `/order/<id>/` (confirmare comandă + status)
- La plasarea comenzii: se salvează comanda + produsele din coș, apoi coșul se golește automat.

## Ce NU e inclus (scop, intenționat)

- Autentificare / cont de utilizator pentru clienți (comanda se poate plasa și fără cont — `user` e opțional pe `Order` și `Review`)
- Plăți online (câmpul `paid` există pe `Order`, dar nu e conectat la niciun procesator de plăți)
- Secțiune de noutăți/blog (a fost eliminată din proiect)
- Stilizare/CSS externă — template-urile folosesc doar `style=""` inline, fără fișier CSS separat

## Fișiere de proiect

- `requirements.txt` — Django 6.0.7 + Pillow (necesar pentru câmpul `image` de la `Dish`)
