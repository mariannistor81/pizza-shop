# Pizzashop — proiect Django

Magazin online de pizza: meniu pe categorii, coș de cumpărături, cod de reducere, checkout, cont de utilizator, urmărire status comandă și panou de administrare complet.

## Cum rulezi proiectul local

### Cerințe

- Python 3.14.5
- Django 6.0.7
- Git

### Instalare pe Windows (PowerShell)

```powershell
cd pizzashop
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Dacă PowerShell blochează activarea mediului virtual, execută:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\venv\Scripts\Activate.ps1
```

### Instalare pe macOS / Linux

```bash
cd pizzashop
python3 -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

### Inițializarea și pornirea aplicației

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py check
python manage.py runserver
```

Deschide aplicația în browser:

- Website: <http://127.0.0.1:8000/>
- Django Admin: <http://127.0.0.1:8000/admin/>

**Notă**: arhivele nu includ `db.sqlite3` — trebuie să rulezi `migrate` ca să-ți creezi baza de date locală, și `createsuperuser` ca să ai cont de admin. Așa nu se mai suprascrie baza ta de date locală (cu contul tău, comenzile tale) de fiecare dată când primești un update de cod.

## Configurare `.env` (opțional)

Fișierul `.env` (langă `manage.py`, ignorat de git) e folosit pentru trimiterea de emailuri reale — formularul de contact și mementourile de coș abandonat. Copiază `.env.example` ca `.env` și completează:

```
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@example.com
EMAIL_HOST_PASSWORD=parola-de-aplicatie-16-caractere   # myaccount.google.com/apppasswords
DEFAULT_FROM_EMAIL=your-email@example.com
```

Fără `.env`, emailurile nu se trimit real — apar în terminalul unde rulează `runserver` (`console.EmailBackend`, setat implicit).

Alte variabile opționale din `.env` (folosite doar ca valori inițiale, la primul `migrate` pe o bază de date nouă — după aceea se editează din admin, vezi mai jos):

- `CART_REMINDER_THRESHOLD_MINUTES` — după câte minute de inactivitate se consideră un coș abandonat (implicit `60`).
- `CART_REMINDER_CHECK_INTERVAL_MINUTES` — la ce interval verifică firul de fundal cât timp rulează `runserver` (implicit `15`).

## Login cu Google și Facebook

Pe lângă formularul clasic (user + parolă), paginile de autentificare/înregistrare au și butoanele **„Continuă cu Google”** și **„Continuă cu Facebook”**. Ca să funcționeze real, trebuie să creezi tu însuți câte o aplicație pe consola de dezvoltatori a fiecărui provider (Anthropic/Claude nu poate crea conturi sau aplicații în numele tău) și să pui datele obținute în `.env` (**nu** în `.env.example` — ăla e doar șablonul).

**Important, diferența dintre cei doi provideri**: Google acceptă `http://127.0.0.1:8000` direct, fără nimic în plus. Facebook **nu** mai acceptă `http://` deloc pentru redirect URI (doar `https://`) — pentru el ai nevoie de un tunel HTTPS către `localhost`, cel mai simplu prin [ngrok](https://ngrok.com) (vezi secțiunea dedicată mai jos).

### Google

1. Intră pe [console.cloud.google.com](https://console.cloud.google.com/) și creează un proiect nou (sau folosește unul existent).
2. Meniu → **APIs & Services** → **Google Auth Platform** (dacă nu apare, caută-l în bara de căutare de sus; apasă **Get Started** dacă e prima dată).
3. Tabul **Audience** → alege **External** → completează numele aplicației (ex: Pizzashop) și emailul tău la **Branding** dacă ți se cere → salvează. Apare apoi un buton **Publish App** — poți să-l apeși liniștit: folosim doar scope-uri de bază (`profile`, `email`), deci publicarea NU cere verificare din partea Google. (Alternativ, poți să nu publici și să te adaugi manual la **Test users**, în aceeași secțiune — merge la fel de bine pentru un proiect rulat local.)
4. Tabul **Clients** → **Create Client** → tip aplicație **Web application**.
5. La **Authorized redirect URIs**, adaugă exact:
   ```
   http://127.0.0.1:8000/accounts/google/login/callback/
   ```
6. Copiază **Client ID** și **Client Secret** generate și pune-le în `.env`:
   ```
   GOOGLE_CLIENT_ID=...
   GOOGLE_CLIENT_SECRET=...
   ```
   **Atenție**: Client ID-ul e lung (70+ caractere) și se termină mereu cu `.apps.googleusercontent.com` — dacă al tău e mult mai scurt, l-ai copiat incomplet.
7. Testezi direct pe `http://127.0.0.1:8000/cont/autentificare/`.

### Facebook

1. Intră pe [developers.facebook.com](https://developers.facebook.com/) → înregistrează-te ca dezvoltator dacă nu ai făcut-o deja (butonul „My Apps” apare abia după înregistrare, la [developers.facebook.com/async/registration](https://developers.facebook.com/async/registration)) → **Create App**.
2. La pasul **Use cases**, alege **„Authenticate and request data from users with Facebook Login”**.
3. La permisiuni, adaugă `email` (opțional, dar necesar) — `public_profile` vine deja inclus obligatoriu. Nu bifa altceva (celelalte cer aprobare Meta).
4. Mergi la **Cazuri de utilizare** (Use cases) → cardul **Facebook Login** → tabul **Settings**. La **Valid OAuth Redirect URIs**, adaugă adresa ta ngrok (vezi mai jos):
   ```
   https://<adresa-ta>.ngrok-free.app/accounts/facebook/login/callback/
   ```
5. Din **App Settings → Basic**: copiază **App ID**, apasă **Show** lângă **App Secret** și copiază-l și pe el; la **App domains**, adaugă `127.0.0.1`. Pune-le în `.env`:
   ```
   FACEBOOK_CLIENT_ID=...
   FACEBOOK_CLIENT_SECRET=...
   ```
6. Cât timp aplicația e în modul „Development” (implicit), doar tu și conturile adăugate manual la **Roles → Test Users/Roles** te poți loga cu Facebook — pentru acces public e nevoie de „App Review” din partea Meta.

#### De ce ai nevoie de ngrok, doar pentru Facebook

Facebook refuză orice redirect URI care nu e `https://` — inclusiv `http://127.0.0.1`. [ngrok](https://ngrok.com) e un tunel gratuit care îți dă o adresă HTTPS publică, temporară, ce trimite traficul către serverul tău local.

1. Descarcă și instalează ngrok, fă-ți cont gratuit, rulează `ngrok config add-authtoken ...` (comanda ți-o dă site-ul lor).
2. Pornește Django normal: `python manage.py runserver`.
3. Într-un terminal nou: `ngrok http 8000`.
4. Îți dă o adresă gen `https://ceva-random.ngrok-free.app` (sau `.ngrok-free.dev`) — copiaz-o.
5. Adaug-o la Facebook (pasul 4 de mai sus) și în `settings.py`:
   ```python
   ALLOWED_HOSTS = ['127.0.0.1', 'localhost', 'ceva-random.ngrok-free.app']
   CSRF_TRUSTED_ORIGINS = ['https://ceva-random.ngrok-free.app']
   SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
   ```
   (`CSRF_TRUSTED_ORIGINS` și `SECURE_PROXY_SSL_HEADER` sunt necesare altfel orice formular — inclusiv login-ul — dă eroare CSRF prin tunel.)
6. **Testezi Facebook Login doar accesând site-ul prin adresa ngrok** (nu prin 127.0.0.1): `https://ceva-random.ngrok-free.app/cont/autentificare/`. Google rămâne testabil normal pe `127.0.0.1:8000`.

Cu planul gratuit, adresa ngrok se schimbă la fiecare repornire a tunelului — trebuie actualizată din nou în Facebook și în `settings.py` de fiecare dată (sau treci pe un domeniu fix, plătit).

### Cele mai frecvente probleme

- **„ID de aplicație nevalid" / „invalid_client" / eroare 401** — aproape mereu înseamnă `GOOGLE_CLIENT_ID`/`FACEBOOK_CLIENT_ID`/`_SECRET` lipsă, greșit sau incomplet copiat în `.env` (verifică și lungimea — vezi nota de la Google mai sus). Repornește serverul după orice modificare în `.env`, doar salvarea fișierului nu e suficientă.
- **`ModuleNotFoundError` la pornirea serverului** — de obicei venv-ul nu e activat (promptul terminalului ar trebui să înceapă cu `(venv)`). Pe Windows, dacă `venv\Scripts\Activate.ps1` refuză să ruleze, încearcă întâi: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned`, apoi activează din nou și rulează `pip install -r requirements.txt` cu venv-ul activ.
- **Eroare CSRF prin ngrok** — verifică `CSRF_TRUSTED_ORIGINS` și `SECURE_PROXY_SSL_HEADER` din pasul de mai sus.
- **„Facebook a detectat că nu folosești o conexiune sigură"** — ai apăsat butonul de Facebook de pe pagina `127.0.0.1` în loc de adresa ngrok.

**Notă generală**: dacă rulezi serverul pe alt host/port decât `127.0.0.1:8000`, folosește acel host în redirect URI, atât pe Google/Facebook cât și în adresa din browser.

## Plata online cu Stripe

La finalizarea comenzii apare si optiunea **"Card online (plata acum)"**, pe langa cele clasice (numerar/card la livrare). Alegand-o, clientul e dus pe o pagina de plata gazduita de Stripe (Stripe Checkout) - nicio informatie de card nu trece prin serverul nostru.

Ca sa functioneze, ai nevoie de un cont Stripe (gratuit) si de cheile de **test**:

1. Intra pe [dashboard.stripe.com/register](https://dashboard.stripe.com/register) si creeaza-ti un cont (nu iti cere date de business reale ca sa incepi in modul de test).
2. Asigura-te ca esti in modul **Test** (comutatorul e vizibil in coltul din dreapta sus al dashboard-ului Stripe).
3. Mergi la **Developers → API keys**. Copiaza **Publishable key** (incepe cu `pk_test_...`) si **Secret key** (incepe cu `sk_test_...`).
4. Pune-le in `.env`:
   ```
   STRIPE_PUBLISHABLE_KEY=pk_test_...
   STRIPE_SECRET_KEY=sk_test_...
   ```
5. Repornește serverul.

Fara aceste chei, optiunea "Card online" ramane vizibila in formular, dar la apasare arata o pagina care spune ca plata nu e configurata inca (nu da eroare urata).

### Testare (fara bani reali)

In modul de test, Stripe accepta orice data viitoare si orice CVC, plus niste numere de card dedicate testarii:

- **4242 4242 4242 4242** - plata reusita
- **4000 0000 0000 0002** - card refuzat (ca sa vezi si scenariul de esec)

Dupa plata reusita, Stripe te trimite inapoi pe pagina comenzii, care acum arata "Platita online". Statusul de plata (`Order.paid`) se seteaza doar dupa ce serverul verifica direct la Stripe (prin `session_id`) ca plata chiar s-a facut - nu se are incredere doar in faptul ca userul a ajuns pe pagina de retur.

### Limitari fata de o integrare completa

- **Fara webhook**: confirmarea platii se intampla doar cand clientul e redirectionat inapoi de Stripe. Daca cineva plateste dar inchide fila inainte de redirect (rar, dar posibil), comanda ramane "Neplatita" - clientul poate apasa din nou "Plateste online acum" din pagina comenzii ca sa reincerce. O integrare de productie ar adauga si un endpoint de webhook (necesita URL public, ex. ngrok in dezvoltare) ca sa prinda si aceste cazuri.
- **Modul Live** nu a fost testat - pentru bani reali, ai nevoie de un cont Stripe complet verificat (date de business) si de cheile din modul Live (`pk_live_...`/`sk_live_...`).

## Notificari email la schimbarea statusului comenzii

Cand modifici statusul unei comenzi din admin (**Order → Orders**, coloana "status": in pregatire / pe drum / livrata), clientul primeste automat un email de confirmare. Nu trebuie sa apesi nimic in plus - notificarea pleaca automat la salvare, doar cand statusul chiar se schimba (nu se retrimite daca modifici alt camp, ex. `paid`).

Foloseste aceleasi setari `EMAIL_*` din `.env` ca formularul de contact - daca nu le-ai completat, mesajul apare doar in terminal (`console.EmailBackend`), fara sa se trimita real. Are nevoie de o adresa de email pe comanda - acum se cere si emailul clientului la finalizarea comenzii (langa telefon).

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
- Login/înregistrare și cu Google sau Facebook (`django-allauth`, rute sub `/accounts/`) — vezi secțiunea „Login cu Google și Facebook” mai jos pentru configurare.
- Fiecare user e adăugat automat într-un grup Django: `Admins` (staff/superuser) sau `Users` (restul), sincronizat printr-un semnal `post_save`.
- Din pagina de profil se pot edita datele de livrare (telefon/adresă), preluate automat la checkout, și se vede istoricul comenzilor.

### `product` — meniul

- **Modele**: `Category`, `Dish`, `Topping`, `Section`, `Review`, `Favorite`
- **Pagini**: `/meniu/` (listă produse pe categorii), `/meniu/pizza/<id>/` (detaliu + recenzii)
- Poți lăsa o recenzie (nume + notă 1-5 + comentariu) direct din pagina de detaliu, cu sau fără cont; recenziile apar public doar după aprobare din admin.
- **Favorite**: userii autentificați pot marca o pizza ca favorită din inimioara de pe card (meniu, pagina principală) sau din pagina de detaliu; lista completă e la `/cont/favorite/` („Favoritele mele”, link în meniul de navigare). Toggle-ul se face prin AJAX, fără reload de pagină.

### `cart` — coșul de cumpărături

- Coșul propriu-zis e ținut în **sesiunea** utilizatorului (`cart/cart.py`), fără model în DB.
- **Pagini**: `/cart/` — actualizare automată (AJAX) la schimbarea cantității sau ștergere, fără reload de pagină.
- Cod de reducere: câmp în coș, procent sau sumă fixă, aplicat o singură dată pe comandă (`order.DiscountCode`).
- **Memento coș abandonat**: pentru userii autentificați, coșul e oglindit în DB (`CartSnapshot`). Un fir de fundal, pornit odată cu `runserver`, verifică periodic coșurile neschimbate și trimite un email de reamintire dacă a trecut pragul configurat. Poate fi rulat și manual/prin cron: `python manage.py send_abandoned_cart_reminders`.
  Pragul de inactivitate, intervalul de verificare și pornit/oprit se editează direct din admin — **Cos → Setari memento cos abandonat** — fără să fie nevoie să atingi `.env` sau să repornești serverul.

### `order` — comanda / checkout

- **Modele**: `Order` (date livrare, metodă plată, cod/sumă/procent reducere, `paid`, `status`: în pregătire / pe drum / livrată), `OrderItem` (produs, toppinguri, preț, cantitate)
- **Pagini**: `/order/create/` (formular de livrare, pornind din coș — prefill din profil dacă ești logat), `/order/<id>/` (confirmare comandă + tracker status)
- La plasarea comenzii: se salvează comanda + produsele din coș, apoi coșul se golește automat.
- Metoda de plată: numerar la livrare, card la livrare, sau **card online** (Stripe Checkout) — vezi secțiunea „Plata online cu Stripe" mai sus.
- La schimbarea statusului din admin, clientul primește automat un email — vezi secțiunea „Notificari email" mai jos.

### `contact` — formular de contact

- **Modele**: `ContactMessage` (nume, email, subiect, mesaj, răspuns)
- Buton „Contact” în footer → formular care salvează mesajul în DB și trimite o notificare pe email către proprietar.
- Din Django Admin se poate răspunde direct la un mesaj (trimite email către client și salvează răspunsul).

## Ce NU e inclus

- Webhook Stripe (confirmarea platii se face doar prin pagina de retur, nu si printr-un endpoint separat notificat direct de Stripe - vezi "Plata online cu Stripe" mai sus pentru detalii si limitari)
- Notificări SMS la schimbarea statusului comenzii (doar email, momentan - vezi "Notificari email" mai sus)
- Adrese multiple salvate per cont (profilul are o singură adresă)

## Fișiere de proiect

- `requirements.txt` — Django 6.0.7 + Pillow (necesar pentru câmpurile `image`)
- `.env.example` — șablon pentru `.env` (trimitere email)
- `pizzashop_schema.dbml` — schema completă a bazei de date, pentru import pe [dbdiagram.io](https://dbdiagram.io)
