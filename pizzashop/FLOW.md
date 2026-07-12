# Pizzashop — Flow-ul aplicației

Document de referință: ce module conține aplicația, cum circulă datele între ele, și scenariile tipice de utilizare pentru **Client (Customer)** și **Proprietar (Owner/Admin)**.

---

## 1. Module

| Modul | Rol | Are model în DB? |
|---|---|---|
| `product` | Meniul: categorii, pizza, recenzii | Da — `Category`, `Pizza`, `Review` |
| `cart` | Coșul de cumpărături | Nu — trăiește în sesiunea browserului |
| `order` | Comenzi/checkout | Da — `Order`, `OrderItem` |
| `future` | Noutăți/blog | Da — `Post` |

Plus:
- **`pizzashop/views.py`** — pagina de start (home), care combină date din `product` și `future`
- **Django admin** (`/admin/`) — panoul de administrare, folosit de Owner pentru tot managementul de conținut

---

## 2. Flow-ul general (harta paginilor)

```
/                    Acasa (hero + pizza recomandate + ultima noutate)
│
├── /meniu/                       Lista de pizza disponibile
│     └── /meniu/pizza/<id>/      Detaliu pizza + recenzii + formular recenzie
│           └── [POST] /meniu/pizza/<id>/review/   → salveaza recenzia, redirect inapoi
│
├── /cart/                        Cosul curent (din sesiune)
│     ├── [POST] /cart/add/<id>/       → adauga pizza in cos
│     ├── [POST] /cart/update/<id>/    → schimba cantitatea
│     └── [POST] /cart/remove/<id>/    → scoate din cos
│
├── /order/create/                Formular date livrare (nume, telefon, adresa)
│     └── [POST] → salveaza Order + OrderItem-uri, goleste cosul
│           └── /order/<id>/      Pagina de confirmare comanda
│
├── /news/                        Lista noutati publicate
│     └── /news/<slug>/           Detaliu noutate
│
└── /admin/                       Panou de administrare (Django admin)
      ├── /admin/product/category/
      ├── /admin/product/pizza/
      ├── /admin/product/review/
      ├── /admin/order/order/
      └── /admin/future/post/
```

---

## 3. Cum circulă datele între module

1. **`product`** definește `Pizza`, care e referită de:
   - `cart` (prin sesiune — nu FK direct, doar `pizza.id`)
   - `order.OrderItem` (FK direct, salvată permanent la plasarea comenzii)
   - `product.Review` (FK direct)
2. **`cart`** nu scrie nimic în baza de date — la finalizarea comenzii, `order.views.order_create` citește conținutul coșului din sesiune, creează `Order` + `OrderItem`, apoi golește coșul.
3. **`future`** e independent — nu are legătură cu celelalte module, doar apare ca teaser pe pagina de start.

---

## 4. Scenarii — Client (Customer)

### Scenariul A: Client nou, comandă simplă
1. Intră pe `/` (Acasă) → vede recomandările și ultima noutate
2. Dă click pe „Vezi meniul” → `/meniu/`
3. Alege o pizza → `/meniu/pizza/3/` (detaliu)
4. Apasă „Adaugă în coș” → pizza intră în sesiune, e redirecționat spre `/cart/`
5. Din coș, ajustează cantitatea sau șterge un produs dacă se răzgândește
6. Apasă „Finalizează comanda” → `/order/create/`
7. Completează nume, telefon, adresă → apasă „Plasează comanda”
8. E redirecționat spre `/order/<id>/` — pagina de confirmare, cu tot ce a comandat și totalul
9. Coșul e golit automat după acest pas

### Scenariul B: Client lasă o recenzie
1. Ajunge pe pagina unei pizza (`/meniu/pizza/<id>/`)
2. Derulează la secțiunea „Recenzii”
3. Completează numele (dacă nu are cont), alege o notă (1–5), scrie un comentariu
4. Apasă „Trimite recenzia” → recenzia apare imediat sub formular, vizibilă pentru toți vizitatorii

### Scenariul C: Client fără cont (guest)
- Nu există login obligatoriu nicăieri în flow — atât comanda cât și recenzia funcționează fără cont
- La recenzie, dacă nu e logat, i se cere să scrie manual un nume (`guest_name`)
- La comandă, `user` rămâne `None` dacă nu e autentificat — comanda tot se salvează normal

### Scenariul D: Client citește noutățile
1. Din nav, apasă „Noutăți” → `/news/`
2. Vede lista de anunțuri publicate (ex: deschidere locație nouă)
3. Dă click pe un titlu → vede articolul complet, cu poză dacă are

---

## 5. Scenarii — Proprietar (Owner / Admin)

Toate acțiunile de mai jos se fac din `/admin/`, după autentificare (`python manage.py createsuperuser` dacă nu există încă un cont).

### Scenariul A: Adaugă o pizza nouă în meniu
1. `/admin/product/category/` → verifică/creează categoria (ex: „Speciale”)
2. `/admin/product/pizza/add/` → completează nume, descriere, preț, poză, categorie, bifează „available”
3. Salvează → pizza apare instant pe `/meniu/` pentru toți clienții

### Scenariul B: Scoate temporar o pizza din meniu (fără s-o șteargă)
1. `/admin/product/pizza/` → găsește pizza, debifează „available” direct din listă (`list_editable`)
2. Pizza dispare de pe `/meniu/`, dar rămâne în baza de date (recenziile și comenzile vechi nu se pierd)

### Scenariul C: Gestionează comenzile primite
1. `/admin/order/order/` → vede toate comenzile, filtrabile după „paid” sau dată
2. Deschide o comandă → vede lista de produse comandate (inline), nume client, telefon, adresă
3. Bifează „paid” după ce a confirmat plata/livrarea, salvează

### Scenariul D: Moderează recenziile
1. `/admin/product/review/` → vede toate recenziile, filtrabile după notă
2. Poate șterge o recenzie nepotrivită (spam, limbaj nepotrivit) direct din listă

### Scenariul E: Publică o noutate
1. `/admin/future/post/add/` → titlu, conținut, poză opțională
2. Slug-ul se generează automat din titlu dacă e lăsat gol
3. Bifează „published” → apare imediat pe `/news/` și ca teaser pe pagina de start

---

## 6. Ce NU acoperă aplicația (intenționat, în stadiul actual)

- Autentificare/cont pentru clienți (comanda și recenzia merg și fără login)
- Plăți online — există câmpul `paid` pe `Order`, dar nu e conectat la niciun procesator real
- Notificări (email/SMS) la plasarea comenzii
- Status de livrare (ex: „în pregătire” → „pe drum” → „livrată”) — momentan doar `paid` (da/nu)
