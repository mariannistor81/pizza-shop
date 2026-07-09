# Pizzashop — proiect Django

## Cum rulezi proiectul local

```bash
cd pizzashop
python -m venv venv
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate
pip install -r requirements.txt

python manage.py runserver
```

Apoi deschide http://127.0.0.1:8000/

Baza de date (`db.sqlite3`) e deja migrată și conține date demo:
- 2 categorii (Clasice, Speciale)
- 3 pizza (Margherita, Diavola — disponibile; Tartufo — indisponibilă)
- 2 recenzii la Margherita

## Cont de admin

Nu există încă un superuser în baza de date livrată. Creează-ți unul:

```bash
python manage.py createsuperuser
```

apoi intră pe http://127.0.0.1:8000/admin/

## Structura aplicațiilor

### `product` — meniul
- **Modele**: `Category`, `Pizza`, `Review`
- **Pagini**: `/` (listă pizza), `/pizza/<id>/` (detaliu + recenzii)
- Poți lăsa o recenzie (notă 1-5 + comentariu) direct din pagina de detaliu.

### `cart` — coșul de cumpărături
- Fără model în DB — coșul e ținut în **sesiunea** utilizatorului (`cart/cart.py`).
- **Pagini**: `/cart/` (vezi coșul), plus rutele POST: adaugă, actualizează cantitate, șterge.

### `order` — comanda / checkout
- **Modele**: `Order` (nume, telefon, adresă, dată, status plătit), `OrderItem` (produs, preț, cantitate)
- **Pagini**: `/order/create/` (formular de livrare, pornind din coș), `/order/<id>/` (confirmare comandă)
- La plasarea comenzii: se salvează comanda + produsele din coș, apoi coșul se golește automat.

### `future` — noutăți / blog
- **Model**: `Post` (titlu, slug, conținut, publicat, dată)
- **Pagini**: `/news/` (listă), `/news/<slug>/` (detaliu)

## Ce NU e inclus (scop, intenționat)

- Autentificare / cont de utilizator pentru clienți (comanda se poate plasa și fără cont — `user` e opțional pe `Order`)
- Plăți online (câmpul `paid` există pe `Order`, dar nu e conectat la niciun procesator de plăți)
- Stilizare/CSS — la cererea ta, template-urile sunt HTML simplu, fără design

## Fișiere de proiect

- `requirements.txt` — Django 6.0.7 + Pillow (necesar pentru câmpul `image` de la `Pizza`)
