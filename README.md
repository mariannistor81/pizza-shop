# Pizzashop — proiect Django

Magazin online de pizza: meniu pe categorii, coș de cumpărături, cod de reducere, checkout, cont de utilizator, urmărire status comandă și panou de administrare complet.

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

Apoi deschide <http://127.0.0.1:8000/>

**Notă**: arhivele nu includ `db.sqlite3` — trebuie să rulezi `migrate` ca să-ți creezi baza de date locală, și `createsuperuser` ca să ai cont de admin. Așa nu se mai suprascrie baza ta de date locală (cu contul tău, comenzile tale) de fiecare dată când primești un update de cod.

## Configurare `.env` (opțional)

Fișierul `.env` (langă `manage.py`, ignorat de git) e folosit pentru trimiterea de emailuri reale — formularul de contact și mementourile de coș abandonat. Copiază `.env.example` ca `.env` și completează:

```
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=adresa@gmail.com
EMAIL_HOST_PASSWORD=parola-de-aplicatie-16-caractere   # myaccount.google.com/apppasswords
DEFAULT_FROM_EMAIL=adresa@gmail.com
```

Fără `.env`, emailurile nu se trimit real — apar în terminalul unde rulează `runserver` (`console.EmailBackend`, setat implicit).

Alte variabile opționale din `.env`:

- `CART_REMINDER_THRESHOLD_MINUTES` — după câte minute de inactivitate se consideră un coș abandonat (implicit `60`).
- `CART_REMINDER_CHECK_INTERVAL_MINUTES` — la ce interval verifică firul de fundal cât timp rulează `runserver` (implicit `15`).

## Cont de admin

```bash
python manage.py createsuperuser
```

apoi intră pe <http://127.0.0.1:8000/admin/>

Userii care nu sunt staff/superuser primesc răspuns **403 Forbidden** dacă încearcă să acceseze `/admin/` (`pizzashop/middleware.py`).

## Structura aplicațiilor

### `pizzashop` — nucleul proiectului

- Pagina principală (`/`), banner rotativ (`Section`), configurare globală (`settings.py`, `urls.py`, `middleware.py`).

### `accounts` — cont de utilizator

- **Modele**: `Profile` (telefon, județ, localitate, adresă — legat 1:1 de `User`)
- **Pagini**: `/cont/inregistrare/`, `/cont/autentificare/`, `/cont/delogare/`, `/cont/profil/`
- La înregistrare, contul e creat și logat imediat (fără verificare prin email).
- Fiecare user e adăugat automat într-un grup Django: `Admins` (staff/superuser) sau `Users` (restul), sincronizat printr-un semnal `post_save`.
- Din pagina de profil se pot edita datele de livrare (telefon/adresă), preluate automat la checkout, și se vede istoricul comenzilor.

### `product` — meniul

- **Modele**: `Category`, `Dish`, `Topping`, `Section`, `Review`
- **Pagini**: `/meniu/` (listă produse pe categorii), `/meniu/pizza/<id>/` (detaliu + recenzii)
- Poți lăsa o recenzie (nume + notă 1-5 + comentariu) direct din pagina de detaliu, cu sau fără cont; recenziile apar public doar după aprobare din admin.

### `cart` — coșul de cumpărături

- Coșul propriu-zis e ținut în **sesiunea** utilizatorului (`cart/cart.py`), fără model în DB.
- **Pagini**: `/cart/` — actualizare automată (AJAX) la schimbarea cantității sau ștergere, fără reload de pagină.
- Cod de reducere: câmp în coș, procent sau sumă fixă, aplicat o singură dată pe comandă (`order.DiscountCode`).
- **Memento coș abandonat**: pentru userii autentificați, coșul e oglindit în DB (`CartSnapshot`). Un fir de fundal, pornit odată cu `runserver`, verifică periodic coșurile neschimbate și trimite un email de reamintire dacă a trecut pragul configurat. Poate fi rulat și manual/prin cron: `python manage.py send_abandoned_cart_reminders`.

### `order` — comanda / checkout

- **Modele**: `Order` (date livrare, metodă plată, cod/sumă/procent reducere, `paid`, `status`: în pregătire / pe drum / livrată), `OrderItem` (produs, toppinguri, preț, cantitate)
- **Pagini**: `/order/create/` (formular de livrare, pornind din coș — prefill din profil dacă ești logat), `/order/<id>/` (confirmare comandă + tracker status)
- La plasarea comenzii: se salvează comanda + produsele din coș, apoi coșul se golește automat.

### `contact` — formular de contact

- **Modele**: `ContactMessage` (nume, email, subiect, mesaj, răspuns)
- Buton „Contact” în footer → formular care salvează mesajul în DB și trimite o notificare pe email către proprietar.
- Din Django Admin se poate răspunde direct la un mesaj (trimite email către client și salvează răspunsul).

## Ce NU e inclus

- Plăți online (câmpul `paid` există pe `Order`, dar nu e conectat la niciun procesator de plăți — doar numerar/card la livrare)
- Notificări automate (SMS/email) la schimbarea statusului comenzii
- Adrese multiple salvate per cont (profilul are o singură adresă)

## Fișiere de proiect

- `requirements.txt` — Django 6.0.7 + Pillow (necesar pentru câmpurile `image`)
- `.env.example` — șablon pentru `.env` (trimitere email)
- `pizzashop_schema.dbml` — schema completă a bazei de date, pentru import pe [dbdiagram.io](https://dbdiagram.io)
