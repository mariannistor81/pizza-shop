# Pizzashop — Flow și Scenarii de Utilizare

Document de referință: arhitectura funcțională a aplicației, fluxul de date între module, și scenariile de utilizare structurate pe roluri.

---

## 1. Prezentare generală

Pizzashop este o aplicație de comandă online pentru un magazin de pizza. Aplicația are trei actori principali:

- **Vizitator (guest)** — navighează meniul, personalizează produse cu toppinguri, plasează comenzi și lasă recenzii, fără a necesita cont
- **Client autentificat** — cont propriu (înregistrare/autentificare directă pe site), profil cu date de livrare salvate, istoric comenzi, primește memento pe email dacă lasă un coș neterminat
- **Owner/Admin** (staff/superuser) — gestionează întregul catalog de produse, toppinguri, coduri de reducere, comenzi, recenzii și mesajele de contact prin panoul de administrare; accesul la `/admin/` e restricționat strict la acest rol

---

## 2. Module și responsabilități

| Modul | Responsabilitate | Persistență |
|---|---|---|
| `pizzashop` | Pagina principală, banner rotativ (`Section`), configurare globală (middleware, settings) | Bază de date (Section) |
| `accounts` | Cont de utilizator (înregistrare/autentificare/profil), grupuri Django (`Admins`/`Users`) | Bază de date |
| `product` | Catalog (Categorie, Dish, Topping), sistem de recenzii | Bază de date |
| `cart` | Coș de cumpărături, cod de reducere, calculul prețurilor per combinație produs+toppinguri, memento cos abandonat | Sesiune (temporar) + `CartSnapshot` (doar pentru useri autentificați) |
| `order` | Comenzi finalizate, coduri de reducere, status de livrare | Bază de date |
| `contact` | Formular de contact + răspuns din admin | Bază de date |

---

## 3. Harta rutelor

| Rută | Acces | Funcție |
|---|---|---|
| `/` | Toți | Pagină de start — banner rotativ, produse recomandate |
| `/meniu/` | Toți | Listă completă produse disponibile, pe categorii |
| `/meniu/pizza/<id>/` | Toți | Detaliu produs — descriere, toppinguri, recenzii |
| `/meniu/pizza/<id>/review/` | Toți | Endpoint POST — înregistrare recenzie |
| `/cart/` | Toți | Vizualizare/gestionare coș, aplicare cod de reducere |
| `/cart/add/<id>/` | Toți | Endpoint POST — adăugare produs în coș |
| `/cart/update/<key>/` | Toți | Endpoint POST — actualizare cantitate |
| `/cart/remove/<key>/` | Toți | Endpoint POST — eliminare din coș |
| `/cart/note/` | Toți | Endpoint POST — mențiuni livrare pentru toată comanda |
| `/cart/discount/apply/` | Toți | Endpoint POST — aplicare cod de reducere (o singură dată per comandă) |
| `/order/create/` | Toți | Formular finalizare comandă (prefill din profil dacă e autentificat) |
| `/order/<id>/` | Toți | Confirmare comandă + status livrare |
| `/cont/inregistrare/` | Vizitator | Creare cont — logare automată, fără verificare pe email |
| `/cont/autentificare/` | Vizitator | Autentificare |
| `/cont/delogare/` | Client autentificat | Delogare |
| `/cont/profil/` | Client autentificat | Editare date livrare + istoric comenzi |
| `/contact/` | Toți | Formular de contact (salvează mesajul + notifică proprietarul pe email) |
| `/admin/` | Doar Admin (`is_staff`) | Panou de administrare — restul primesc 403 Forbidden |

---

## 4. Fluxul de date

1. **`Dish`** este entitatea centrală — referită de `Review`, `Cart` (prin id, nu FK direct) și `OrderItem`
2. **Coșul** nu are tabel propriu pentru datele "vii" — fiecare linie e identificată printr-o cheie compusă din id-ul produsului și id-urile toppingurilor selectate, sortate. Pentru userii autentificați, coșul e oglindit suplimentar într-un `CartSnapshot` (doar pentru detectarea coșurilor abandonate, nu pentru restaurare cross-device)
3. **Cod de reducere**: se aplică o singură dată pe coș (procent sau sumă fixă), nu poate fi eliminat după aplicare; la finalizarea comenzii, codul și suma calculată sunt copiate pe `Order` (`discount_code`, `discount_amount`, `discount_percent`)
4. La finalizarea comenzii, conținutul coșului (inclusiv reducerea aplicată) este transcris permanent în `Order` + `OrderItem`, iar coșul este golit
5. **Toppingurile** au un flag `available` — dacă un topping este dezactivat, dispare automat din toate punctele de selecție (meniu, pagină detaliu), fără intervenție manuală per produs
6. **Statusul comenzii** (`În pregătire` / `Pe drum` / `Livrată`) este controlat exclusiv de Owner și afișat Clientului ca element vizual (tracker) pe pagina de confirmare
7. **Grupuri Django**: la fiecare salvare a unui `User`, un semnal `post_save` îl adaugă automat în grupul `Admins` (dacă `is_staff`/`is_superuser`) sau `Users` (restul) — sincronizare automată, fără intervenție manuală din admin
8. **Memento cos abandonat**: pentru useri autentificați, dacă `CartSnapshot` nu se modifică timp de `CART_REMINDER_THRESHOLD_MINUTES` (implicit 60 min), un fir de fundal (pornit cu `runserver`) sau comanda `send_abandoned_cart_reminders` trimite un email de reamintire; se resetează automat dacă userul mai modifică ulterior coșul
9. **Mesaj de contact**: formularul salvează un `ContactMessage` și notifică proprietarul pe email; răspunsul se trimite tot pe email, direct din Django Admin, și se salvează pe aceeași înregistrare (`reply_text`, `replied_at`)

---

## 5. Scenarii — Vizitator / Client autentificat

### 5.1 Creare cont și autentificare

| Pas | Acțiune | Rezultat sistem |
|---|---|---|
| 1 | Accesează `/cont/inregistrare/` | Completează username, email, parolă |
| 2 | Trimite formularul | Contul e creat, userul e logat automat imediat (fără pas de verificare pe email); e adăugat automat în grupul `Users` |
| 3 | Accesează `/cont/profil/` | Completează telefon, județ, localitate, adresă (model `Profile`) |
| 4 | Plasează o comandă ulterior | Datele de livrare din profil sunt preluate automat (prefill) pe formularul de checkout |
| 5 | Revine în `/cont/profil/` | Vede istoricul comenzilor plasate cu acest cont |

### 5.2 Plasare comandă cu produs personalizat și cod de reducere

| Pas | Acțiune | Rezultat sistem |
|---|---|---|
| 1 | Accesează `/meniu/pizza/<id>/` | Vede produsul, toppingurile disponibile cu preț individual |
| 2 | Selectează toppinguri (checkbox) și cantitate | — |
| 3 | Apasă „Adaugă în coș" | Produsul + toppingurile selectate devin o linie nouă în coș; prețul unitar = preț produs + suma toppingurilor |
| 4 | Accesează `/cart/` | Vede badge-ul de coș actualizat, linia produsului cu toppingurile afișate |
| 5 | Modifică cantitatea | Subtotalul liniei și totalul general se recalculează automat (AJAX), fără reîncărcare de pagină |
| 6 | Introduce un cod de reducere valid | Reducerea (procent sau sumă fixă) e aplicată și afișată deasupra totalului; codul nu mai poate fi eliminat |
| 7 | Accesează `/order/create/` | Vede sumar coș (subtotal, reducere, total de plată); dacă e autentificat, datele de livrare sunt precompletate din profil |
| 8 | Confirmă comanda | Comanda + reducerea aplicată sunt salvate în baza de date; coșul e golit; e redirecționat spre pagina de confirmare |
| 9 | Vizualizează `/order/<id>/` | Vede tracker-ul de livrare cu statusul curent (implicit „În pregătire") |

### 5.3 Coș abandonat (doar cont autentificat)

| Pas | Acțiune | Rezultat sistem |
|---|---|---|
| 1 | Adaugă produse în coș, apoi părăsește site-ul fără să finalizeze comanda | `CartSnapshot` reține conținutul coșului pentru contul respectiv |
| 2 | Trece pragul configurat (implicit 60 minute) fără nicio modificare a coșului | Primește un email de memento cu produsele rămase în coș |
| 3 | Revine și modifică din nou coșul | Contorul se resetează — va primi un nou memento doar dacă rămâne iar inactiv |

### 5.4 Adăugare recenzie

| Pas | Acțiune | Rezultat sistem |
|---|---|---|
| 1 | Accesează pagina unui produs | Vede recenziile aprobate (nume, notă, comentariu, dată) |
| 2 | Completează formularul (nume, notă 1-5, comentariu) | Câmpul de nume e liber completabil dacă nu e autentificat; dacă e logat, se preia automat din cont |
| 3 | Trimite formularul | Recenzia e salvată, dar apare public doar după aprobare din admin (`approved=True`) |

### 5.5 Formular de contact

| Pas | Acțiune | Rezultat sistem |
|---|---|---|
| 1 | Apasă butonul „Contact" din footer | Ajunge pe `/contact/` |
| 2 | Completează nume, email, subiect, mesaj | — |
| 3 | Trimite formularul | Mesajul e salvat (`ContactMessage`) și proprietarul primește o notificare pe email |

### 5.6 Constrângeri de acces

- Nu este necesar cont pentru comandă sau recenzie — rămân disponibile și pentru vizitatori
- Coșul „viu" este specific sesiunii browserului curent — nu persistă între dispozitive sau după ștergerea cookie-urilor, indiferent dacă userul e autentificat (`CartSnapshot` e folosit doar pentru memento, nu pentru restaurare)
- Un produs marcat indisponibil (`available=False`) nu poate fi adăugat în coș, chiar dacă e accesat direct printr-un URL cunoscut
- Un cod de reducere expirat, dezactivat sau inexistent este respins la aplicare
- Un user care nu e în grupul `Admins` (`is_staff`) primește răspuns 403 Forbidden dacă accesează `/admin/` direct

---

## 6. Scenarii — Owner/Admin

Toate acțiunile de mai jos necesită autentificare cu cont din grupul `Admins` (`is_staff`/`is_superuser`), prin `/admin/`.

### 6.1 Administrare catalog

| Acțiune | Locație admin | Efect |
|---|---|---|
| Adăugare produs nou | Product → Dish → Add | Produsul apare pe `/meniu/` dacă `available=True` |
| Dezactivare temporară produs | Product → Dish (editare inline `available`) | Produsul dispare din listă, dar rămâne referit de comenzi/recenzii istorice |
| Modificare preț | Product → Dish (editare inline `price`) | Prețul nou se aplică din momentul modificării; comenzile deja plasate păstrează prețul de la momentul comenzii |
| Asociere toppinguri la produs | Product → Dish → câmp Toppings (selector dublu) | Toppingurile bifate devin disponibile pentru selecție pe pagina produsului |

### 6.2 Administrare toppinguri

| Acțiune | Locație admin | Efect |
|---|---|---|
| Creare topping | Product → Topping → Add | Disponibil pentru asociere la produse |
| Modificare preț topping | Product → Topping (editare inline `price`) | Se aplică la următoarele adăugări în coș |
| Dezactivare topping | Product → Topping (editare inline `available`) | Dispare automat de pe toate produsele la care era asociat, fără a fi necesară editarea fiecărui produs |

### 6.3 Coduri de reducere

| Acțiune | Locație admin | Efect |
|---|---|---|
| Creare cod | Order → Discount Code → Add | Codul (procent sau sumă fixă) devine aplicabil imediat în coș, dacă e `active` |
| Dezactivare/expirare | Order → Discount Code (editare `active`/`valid_until`) | Codul e respins la aplicare din coș, chiar dacă e introdus corect |

### 6.4 Administrare comenzi

| Acțiune | Locație admin | Efect |
|---|---|---|
| Vizualizare comenzi | Order → Order | Listă filtrabilă după status și dată, cu produsele fiecărei comenzi vizibile inline, inclusiv reducerea aplicată |
| Actualizare status livrare | Order → Order (editare inline `status`) | Clientul vede tracker-ul actualizat la următoarea accesare a paginii comenzii |
| Marcare plată | Order → Order (editare inline `paid`) | Marcaj intern, fără integrare cu procesator de plăți |

### 6.5 Moderare recenzii

| Acțiune | Locație admin | Efect |
|---|---|---|
| Aprobare/respingere recenzie | Product → Review → acțiune în masă | Recenzia apare/dispare de pe pagina produsului în funcție de `approved` |
| Ștergere recenzie | Product → Review → selectare → Delete | Recenzia dispare imediat de pe pagina produsului |

### 6.6 Utilizatori și grupuri

| Acțiune | Locație admin | Efect |
|---|---|---|
| Promovare user la staff | Auth → Users (editare `is_staff`) | Semnalul `post_save` îl mută automat din grupul `Users` în `Admins`; capătă acces la `/admin/` |
| Editare telefon/adresă | Auth → Users → Personal info (câmpuri extra din `Profile`) | Se reflectă și în profilul propriu al userului |

### 6.7 Mesaje de contact

| Acțiune | Locație admin | Efect |
|---|---|---|
| Vizualizare mesaje | Contact → Contact Message | Listă filtrabilă după `resolved` |
| Răspuns direct din admin | Contact → Contact Message → Reply | Trimite email către client, salvează răspunsul (`reply_text`, `replied_at`) și marchează mesajul ca rezolvat |

### 6.8 Memento cos abandonat (operațional)

| Acțiune | Cum | Efect |
|---|---|---|
| Rulare automată | Fir de fundal, pornit odată cu `python manage.py runserver` | Verifică periodic (implicit la 15 minute) coșurile neschimbate și trimite mementouri |
| Rulare manuală/cron | `python manage.py send_abandoned_cart_reminders` | Utilă pentru un mediu de producție fără `runserver` continuu (ex: cron/Task Scheduler) |

---

## 7. Limitări cunoscute (scop actual)

| Funcționalitate | Status |
|---|---|
| Procesare plăți online | Neimplementat — există doar marcaj intern `paid`, plata rămâne numerar/card la livrare |
| Notificări automate la schimbarea statusului comenzii | Neimplementat (SMS/email la fiecare tranziție de status) |
| Persistență/restaurare coș între dispozitive | Neimplementat — `CartSnapshot` există doar pentru detectarea coșurilor abandonate, nu restaurează coșul pe alt dispozitiv |
| Adrese multiple salvate per cont | Neimplementat — profilul are o singură adresă |
| Verificare email la înregistrare | Eliminat intenționat — contul e activ imediat după înregistrare |

---

## 8. Identitate vizuală

Sistem de culori: cărbune (`#14110f`), măsline (`#5b6d3f` / `#9ab868`), paprika (`#b5451b`), fundal verde deschis. Tipografie: `Fraunces` (titluri), `Inter` (text), `JetBrains Mono` (etichete/status). Elemente distinctive: tracker orizontal de livrare pe pagina de confirmare comandă, carduri de produs cu buton verde „Vezi mai mult..." ancorat jos, badge-uri ANPC SAL/SOL în footer.
