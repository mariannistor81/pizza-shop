# Pizzashop — Flow și Scenarii de Utilizare

Document de referință: arhitectura funcțională a aplicației, fluxul de date între module, și scenariile de utilizare structurate pe roluri.

---

## 1. Prezentare generală

Pizzashop este o aplicație de comandă online pentru un magazin de pizza. Aplicația are doi actori principali:

- **Client** — vizitator al site-ului, poate naviga meniul, personaliza produse cu toppinguri, plasa comenzi și lăsa recenzii, fără a necesita cont
- **Owner** (proprietar/administrator) — gestionează întregul catalog de produse, toppinguri, comenzi și recenzii prin panoul de administrare

---

## 2. Module și responsabilități

| Modul | Responsabilitate | Persistență |
|---|---|---|
| `product` | Catalog (Categorie, Dish, Topping), sistem de recenzii | Bază de date |
| `cart` | Coș de cumpărături, calculul prețurilor per combinație produs+toppinguri | Sesiune (temporar) |
| `order` | Comenzi finalizate, status de livrare | Bază de date |

---

## 3. Harta rutelor

| Rută | Acces | Funcție |
|---|---|---|
| `/` | Client | Pagină de start — produse recomandate |
| `/meniu/` | Client | Listă completă produse disponibile |
| `/meniu/pizza/<id>/` | Client | Detaliu produs — descriere, toppinguri, recenzii |
| `/meniu/pizza/<id>/review/` | Client | Endpoint POST — înregistrare recenzie |
| `/cart/` | Client | Vizualizare/gestionare coș |
| `/cart/add/<id>/` | Client | Endpoint POST — adăugare produs în coș |
| `/cart/update/<key>/` | Client | Endpoint POST — actualizare cantitate |
| `/cart/remove/<key>/` | Client | Endpoint POST — eliminare din coș |
| `/order/create/` | Client | Formular finalizare comandă |
| `/order/<id>/` | Client | Confirmare comandă + status livrare |
| `/admin/` | Owner | Panou de administrare |

---

## 4. Fluxul de date

1. **`Dish`** este entitatea centrală — referită de `Review`, `Cart` (prin id, nu FK direct) și `OrderItem`
2. **Coșul** nu are tabel propriu în baza de date. Fiecare linie din coș e identificată printr-o cheie compusă din id-ul produsului și id-urile toppingurilor selectate, sortate — astfel, aceeași pizza cu combinații diferite de toppinguri devine automat o linie separată
3. La finalizarea comenzii, conținutul coșului este transcris permanent în `Order` + `OrderItem`, iar coșul este golit
4. **Toppingurile** au un flag `available` — dacă un topping este dezactivat, dispare automat din toate punctele de selecție (meniu, pagină detaliu), fără intervenție manuală per produs
5. **Statusul comenzii** (`În pregătire` / `Pe drum` / `Livrată`) este controlat exclusiv de Owner și afișat Clientului ca element vizual (tracker) pe pagina de confirmare

---

## 5. Scenarii — Client

### 5.1 Plasare comandă cu produs personalizat

| Pas | Acțiune | Rezultat sistem |
|---|---|---|
| 1 | Accesează `/meniu/pizza/<id>/` | Vede produsul, toppingurile disponibile cu preț individual |
| 2 | Selectează toppinguri (checkbox) și cantitate | — |
| 3 | Apasă „Adaugă în coș" | Produsul + toppingurile selectate devin o linie nouă în coș; prețul unitar = preț produs + suma toppingurilor |
| 4 | Accesează `/cart/` | Vede badge-ul de coș actualizat (cantitate totală), linia produsului cu toppingurile afișate |
| 5 | Modifică cantitatea | Subtotalul liniei și totalul general se recalculează automat (AJAX), fără reîncărcare de pagină |
| 6 | Accesează `/order/create/` | Vede sumar coș, completează date de livrare (nume, telefon, adresă) |
| 7 | Confirmă comanda | Comanda e salvată în baza de date; coșul e golit; e redirecționat spre pagina de confirmare |
| 8 | Vizualizează `/order/<id>/` | Vede tracker-ul de livrare cu statusul curent (implicit „În pregătire") |

### 5.2 Adăugare recenzie

| Pas | Acțiune | Rezultat sistem |
|---|---|---|
| 1 | Accesează pagina unui produs | Vede recenziile existente (nume, notă, comentariu, dată) |
| 2 | Completează formularul (nume, notă 1-5, comentariu) | Câmpul de nume e liber completabil — nu e legat de un cont, indiferent dacă utilizatorul e autentificat sau nu |
| 3 | Trimite formularul | Recenzia e salvată și afișată imediat |

### 5.3 Constrângeri de acces

- Nu este necesar cont pentru nicio acțiune (comandă, recenzie)
- Coșul este specific sesiunii browserului curent — nu persistă între dispozitive sau după ștergerea cookie-urilor
- Un produs marcat indisponibil (`available=False`) nu poate fi adăugat în coș, chiar dacă e accesat direct printr-un URL cunoscut

---

## 6. Scenarii — Owner

Toate acțiunile de mai jos necesită autentificare cu cont de tip `is_staff`/`is_superuser`, prin `/admin/`.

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

### 6.3 Administrare comenzi

| Acțiune | Locație admin | Efect |
|---|---|---|
| Vizualizare comenzi | Order → Order | Listă filtrabilă după status și dată, cu produsele fiecărei comenzi vizibile inline |
| Actualizare status livrare | Order → Order (editare inline `status`) | Clientul vede tracker-ul actualizat la următoarea accesare a paginii comenzii |
| Marcare plată | Order → Order (editare inline `paid`) | Marcaj intern, fără integrare cu procesator de plăți |

### 6.4 Moderare recenzii

| Acțiune | Locație admin | Efect |
|---|---|---|
| Ștergere recenzie | Product → Review → selectare → Delete | Recenzia dispare imediat de pe pagina produsului |

---

## 7. Limitări cunoscute (scop actual)

| Funcționalitate | Status |
|---|---|
| Autentificare/cont pentru clienți | Neimplementat — nu e necesar pentru fluxurile curente |
| Procesare plăți online | Neimplementat — există doar marcaj intern `paid` |
| Notificări automate (email/SMS) la schimbarea statusului | Neimplementat |
| Persistență coș între dispozitive/sesiuni | Neimplementat — coșul e legat de sesiunea browserului |
| Istoric comenzi per client | Neimplementat — nu există asociere client-cont |

---

## 8. Identitate vizuală

Sistem de culori: cărbune (`#14110f`), măsline (`#5b6d3f` / `#7c9a4a`), paprika (`#b5451b`), fundal verde deschis (`#e8efdc`). Tipografie: `Fraunces` (titluri), `Inter` (text), `JetBrains Mono` (etichete/status). Element distinctiv: tracker orizontal de livrare pe pagina de confirmare comandă, reflectând statusul real al comenzii din baza de date.
