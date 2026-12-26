# Pizzashop — Software Test Cases

## 1. Document Information

| Field             | Details                                                         |
| ----------------- | --------------------------------------------------------------- |
| Project           | Pizzashop                                                       |
| Document ID       | TC-PIZZA-001                                                    |
| Version | 1.6 |
| Author            | Marian Nistor                                                   |
| Role              | Software Tester / QA Engineer (Portfolio Project)               |
| Created           | December 19, 2026                                               |
| Last Updated | 2026-12-26 |
| Status | Final QA reconciliation approved for Local QA — documentation integration pending |
| Test Cycle | Cycle 01 + Post-Cycle Retesting + Final QA (Local QA approval recorded) |
| Related Test Plan | [TP-PIZZA-001](TEST_PLAN.md)                                    |
| Baseline Commit   | 7f5bbda                                                         |
| Correction Branch | `fix/BUG-PIZZA-001`                                               |

### Revision History

| Version | Date       | Author        | Description                                                                                                                                                                                          |
| ------- | ---------- | ------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1.0     | 2026-12-19 | Marian Nistor | Initial test case design covering 120 test cases across 22 functional modules and testing areas.                                                                                                     |
| 1.1     | 2026-12-21 | Marian Nistor | Added five order authorization and payment security regression test cases following the resolution of BUG-PIZZA-003. Updated test design statistics, module distribution, and priority distribution. |
| 1.2     | 2026-12-23 | Marian Nistor | Documented password recovery QA adaptations, five supplementary scenarios and 26 automated regression references while preserving all 125 formal test cases and their traceability.                  |
| 1.3 | 2026-12-24 | Marian Nistor | Recorded BUG-PIZZA-002 integration, post-integration regression and closure; preserved historical formal results. |
| 1.4 | 2026-12-24 | Marian Nistor | Recorded BUG-PIZZA-001 local corrective verification, evidence and pending integration. |
| 1.5 | 2026-12-24 | Marian Nistor | Recorded BUG-PIZZA-001 integration, post-integration regression and closure disposition; preserved historical formal results. |
| 1.6 | 2026-12-26 | QA review | Recorded owner-approved Local QA reconciliation and release decision, scope limitations and preserved historical results. |

**Current revision notice:** Owner-approved Final QA reconciliation for application baseline `5b47099bf48be57b872f841ab6020a4f4d389748` (main). Refer to the final QA section for approved Local QA dispositions, evidence limitations and release decision. Earlier baseline, defect, status and metric statements remain historical where superseded. Documentation-only pull request review and integration remain pending.

## 2. Purpose

This document defines reusable manual test cases for validating the functional and non-functional requirements of the Pizzashop web application.

Test cases are organized by functional module and mapped to the requirements identified in the Software Test Plan.

Actual results, execution dates, execution statuses, and defect references will be recorded separately in TEST_EXECUTION.md.

The supplementary scenarios and automated regression inventory in Sections 30 and 31 complement the formal manual catalog. They are maintained separately and do not increase the formal test case count.

## 3. General Preconditions

Unless otherwise specified, the following preconditions apply:

- The application server is running.
- Required dependencies are installed.
- Database migrations have been applied.
- The application is accessible using the base URL of the selected test environment.
- The database contains suitable test products and categories.
- Google Chrome is available.
- Test data does not contain real customer personal information.
- The browser is initialized in the state required by each test case.

### Test Environment Configuration

| Configuration   | Local Development        | Isolated Local QA        |
| --------------- | ------------------------ | ------------------------ |
| Base URL        | <http://127.0.0.1:8000/> | <http://127.0.0.1:8001/> |
| Django settings | pizzashop.settings       | pizzashop.settings_qa    |

### Isolated QA Environment

The following configuration applies to post-cycle defect retesting and regression testing in the isolated QA environment:

- Dedicated SQLite database: `db_qa.sqlite3`.
- Dedicated media directory: `media_qa`.
- File-based email backend with output stored in `qa_emails`.
- Background scheduler disabled.
- Stripe test mode enabled for online payment testing.
- Dedicated QA session and CSRF cookies.
- Fictional customer information and dedicated test accounts.

The isolated QA environment is started using:

```powershell
python manage.py runserver 127.0.0.1:8001 --settings=pizzashop.settings_qa
```

Test case URLs must be interpreted relative to the base URL of the selected test environment.

Independent browser sessions must be used when verifying authorization boundaries between registered customers, guest customers, and unauthenticated visitors.

The actual environment used for each test execution must be recorded in TEST_EXECUTION.md.

### Password Recovery QA Preconditions

Use an active dedicated fictional account with a usable password, an isolated browser session, and the QA file-based email backend. Inspect generated messages in `qa_emails` without exposing reset tokens or credentials. Verify the QA origin and reset route. Automated tests use an isolated test database and the in-memory email backend; CSRF tests explicitly enforce CSRF checks. Controlled token timestamps may be used for expiration testing without changing the configured timeout.

## 4. Homepage and Navigation

Requirement: REQ-001

### TC-HOME-001 — Verify homepage loading

| Field          | Details                        |
| -------------- | ------------------------------ |
| Test Case ID   | TC-HOME-001                    |
| Requirement ID | REQ-001                        |
| Module         | Homepage                       |
| Priority       | High                           |
| Test Type      | Functional, Smoke              |
| Preconditions  | Application server is running. |
| Test Data      | Application homepage URL       |

| Step | Action                                | Expected Result                                                       |
| ---- | ------------------------------------- | --------------------------------------------------------------------- |
| 1    | Open Google Chrome.                   | The browser opens successfully.                                       |
| 2    | Navigate to the application homepage. | The homepage loads successfully.                                      |
| 3    | Inspect the main page sections.       | Navigation, promotional content, and featured products are displayed. |
| 4    | Inspect the page for visible errors.  | No application error page or unhandled exception is displayed.        |

### TC-HOME-002 — Verify navigation to the product catalog

| Field          | Details                         |
| -------------- | ------------------------------- |
| Test Case ID   | TC-HOME-002                     |
| Requirement ID | REQ-001                         |
| Module         | Homepage                        |
| Priority       | High                            |
| Test Type      | Functional, Navigation          |
| Preconditions  | The homepage is displayed.      |
| Test Data      | Product catalog navigation link |

| Step | Action                           | Expected Result                                          |
| ---- | -------------------------------- | -------------------------------------------------------- |
| 1    | Locate the main navigation menu. | The navigation menu is visible.                          |
| 2    | Select the product catalog link. | The product catalog page opens.                          |
| 3    | Inspect the destination page.    | Product categories and available products are displayed. |

### TC-HOME-003 — Verify homepage product images

| Field          | Details                                                 |
| -------------- | ------------------------------------------------------- |
| Test Case ID   | TC-HOME-003                                             |
| Requirement ID | REQ-001                                                 |
| Module         | Homepage                                                |
| Priority       | Medium                                                  |
| Test Type      | Functional, UI                                          |
| Preconditions  | Featured products with configured images are available. |
| Test Data      | Featured product images                                 |

| Step | Action                                | Expected Result                                              |
| ---- | ------------------------------------- | ------------------------------------------------------------ |
| 1    | Open the homepage.                    | The homepage loads successfully.                             |
| 2    | Locate the featured products section. | Featured product cards are displayed.                        |
| 3    | Inspect the product images.           | Configured images load without broken image indicators.      |
| 4    | Inspect the image layout.             | Images do not obscure product names or interactive controls. |

### TC-HOME-004 — Verify featured product navigation

| Field          | Details                                     |
| -------------- | ------------------------------------------- |
| Test Case ID   | TC-HOME-004                                 |
| Requirement ID | REQ-001                                     |
| Module         | Homepage                                    |
| Priority       | Medium                                      |
| Test Type      | Functional                                  |
| Preconditions  | At least one featured product is available. |
| Test Data      | An available featured product               |

| Step | Action                                                            | Expected Result                                         |
| ---- | ----------------------------------------------------------------- | ------------------------------------------------------- |
| 1    | Open the homepage.                                                | Featured products are displayed.                        |
| 2    | Identify a featured product and note its name.                    | The product name is visible.                            |
| 3    | Open the selected product using its available navigation control. | The corresponding product details page opens.           |
| 4    | Compare the product name with the selected product.               | The product details correspond to the selected product. |

### TC-HOME-005 — Verify homepage horizontal overflow

| Field          | Details                                      |
| -------------- | -------------------------------------------- |
| Test Case ID   | TC-HOME-005                                  |
| Requirement ID | REQ-001, REQ-021                             |
| Module         | Homepage                                     |
| Priority       | Medium                                       |
| Test Type      | UI, Usability, Responsive                    |
| Preconditions  | Chrome DevTools is available.                |
| Test Data      | Viewports: 1366 × 768 and 1920 × 1080 pixels |

| Step | Action                                                       | Expected Result                                                    |
| ---- | ------------------------------------------------------------ | ------------------------------------------------------------------ |
| 1    | Open the homepage.                                           | The homepage loads successfully.                                   |
| 2    | Set the viewport to 1366 × 768 pixels using Chrome DevTools. | The homepage adapts to the selected viewport.                      |
| 3    | Inspect the page for horizontal overflow.                    | No unintended page-level horizontal scrolling is required.         |
| 4    | Set the viewport to 1920 × 1080 pixels.                      | The homepage adapts to the larger viewport.                        |
| 5    | Inspect the navigation, banners, and product cards.          | Content remains accessible without unintended horizontal overflow. |

### TC-HOME-006 — Verify navigation back to the homepage

| Field          | Details                            |
| -------------- | ---------------------------------- |
| Test Case ID   | TC-HOME-006                        |
| Requirement ID | REQ-001                            |
| Module         | Homepage                           |
| Priority       | Medium                             |
| Test Type      | Functional, Navigation             |
| Preconditions  | The product catalog is accessible. |
| Test Data      | Homepage navigation control        |

| Step | Action                                  | Expected Result                                           |
| ---- | --------------------------------------- | --------------------------------------------------------- |
| 1    | Open the product catalog.               | The product catalog is displayed.                         |
| 2    | Locate the homepage navigation control. | The homepage navigation control is available.             |
| 3    | Select the homepage navigation control. | The application returns to the homepage.                  |
| 4    | Inspect the destination page.           | Homepage content is displayed without application errors. |

## 5. Product Catalog and Categories

Requirement: REQ-002

### TC-CAT-001 — Verify product catalog loading

| Field          | Details                                        |
| -------------- | ---------------------------------------------- |
| Test Case ID   | TC-CAT-001                                     |
| Requirement ID | REQ-002                                        |
| Module         | Product Catalog                                |
| Priority       | High                                           |
| Test Type      | Functional, Smoke                              |
| Preconditions  | Products and categories exist in the database. |
| Test Data      | Product catalog navigation link                |

| Step | Action                               | Expected Result                                                       |
| ---- | ------------------------------------ | --------------------------------------------------------------------- |
| 1    | Open the application homepage.       | The homepage is displayed.                                            |
| 2    | Navigate to the product catalog.     | The catalog loads successfully.                                       |
| 3    | Inspect the available product cards. | Available products are displayed.                                     |
| 4    | Inspect product information.         | Product names, configured images, and displayed prices are available. |

### TC-CAT-002 — Verify product category selection

| Field          | Details                                                        |
| -------------- | -------------------------------------------------------------- |
| Test Case ID   | TC-CAT-002                                                     |
| Requirement ID | REQ-002                                                        |
| Module         | Product Catalog                                                |
| Priority       | High                                                           |
| Test Type      | Functional                                                     |
| Test Technique | Equivalence Partitioning                                       |
| Preconditions  | Pizza, Burgeri, and Platouri categories contain test products. |
| Test Data      | Pizza, Burgeri, Platouri                                       |

| Step | Action                                                       | Expected Result                                                                       |
| ---- | ------------------------------------------------------------ | ------------------------------------------------------------------------------------- |
| 1    | Open the product catalog.                                    | Available categories are displayed.                                                   |
| 2    | Select Pizza.                                                | Products belonging to the Pizza category are displayed.                               |
| 3    | Select Burgeri.                                              | Products belonging to the Burgeri category are displayed.                             |
| 4    | Select Platouri.                                             | Products belonging to the Platouri category are displayed.                            |
| 5    | Compare displayed products with their configured categories. | No products from unrelated categories are displayed in the selected category results. |

### TC-CAT-003 — Verify product card information

| Field          | Details                                                    |
| -------------- | ---------------------------------------------------------- |
| Test Case ID   | TC-CAT-003                                                 |
| Requirement ID | REQ-002                                                    |
| Module         | Product Catalog                                            |
| Priority       | High                                                       |
| Test Type      | Functional, Data Validation                                |
| Preconditions  | A reference product with known configuration is available. |
| Test Data      | Pizza Margherita or another configured reference product   |

| Step | Action                                                                          | Expected Result                                                                        |
| ---- | ------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| 1    | Record the reference product information from its administration configuration. | The expected product information is available.                                         |
| 2    | Open the product catalog.                                                       | The catalog is displayed.                                                              |
| 3    | Locate the reference product.                                                   | The corresponding product card is displayed.                                           |
| 4    | Compare the displayed name and price with the reference data.                   | The displayed information matches the configured product and applicable pricing rules. |

### TC-CAT-004 — Verify navigation to product details

| Field          | Details                                       |
| -------------- | --------------------------------------------- |
| Test Case ID   | TC-CAT-004                                    |
| Requirement ID | REQ-002, REQ-003                              |
| Module         | Product Catalog                               |
| Priority       | High                                          |
| Test Type      | Functional                                    |
| Preconditions  | Pizza Margherita is available in the catalog. |
| Test Data      | Pizza Margherita                              |

| Step | Action                           | Expected Result                                            |
| ---- | -------------------------------- | ---------------------------------------------------------- |
| 1    | Open the product catalog.        | The catalog loads successfully.                            |
| 2    | Select the Pizza category.       | Available pizza products are displayed.                    |
| 3    | Locate Pizza Margherita.         | The corresponding product card is displayed.               |
| 4    | Open the product details page.   | The Pizza Margherita details page opens.                   |
| 5    | Inspect the product information. | The displayed information corresponds to Pizza Margherita. |

### TC-CAT-005 — Verify product image and description consistency

| Field          | Details                                                  |
| -------------- | -------------------------------------------------------- |
| Test Case ID   | TC-CAT-005                                               |
| Requirement ID | REQ-002                                                  |
| Module         | Product Catalog                                          |
| Priority       | Medium                                                   |
| Test Type      | UI, Content Validation                                   |
| Test Technique | Checklist-Based Testing                                  |
| Preconditions  | Reference product descriptions and images are available. |
| Test Data      | Pizza Margherita and Pizza Diavola                       |

| Step | Action                                                   | Expected Result                                                         |
| ---- | -------------------------------------------------------- | ----------------------------------------------------------------------- |
| 1    | Open the Pizza category.                                 | Available pizza products are displayed.                                 |
| 2    | Locate Pizza Margherita.                                 | The corresponding product card is displayed.                            |
| 3    | Compare the product image with its name and description. | The image is consistent with the described product and its ingredients. |
| 4    | Repeat the comparison for Pizza Diavola.                 | The image is consistent with the described product and its ingredients. |
| 5    | Record any visible inconsistencies.                      | No misleading product image or description is identified.               |

### TC-CAT-006 — Verify catalog behavior for a nonexistent category

| Field          | Details                                                            |
| -------------- | ------------------------------------------------------------------ |
| Test Case ID   | TC-CAT-006                                                         |
| Requirement ID | REQ-002                                                            |
| Module         | Product Catalog                                                    |
| Priority       | Medium                                                             |
| Test Type      | Negative, Functional                                               |
| Test Technique | Equivalence Partitioning                                           |
| Preconditions  | The category URL structure has been identified.                    |
| Test Data      | A nonexistent category identifier matching the expected URL format |

| Step | Action                                                                     | Expected Result                                                                                                                         |
| ---- | -------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| 1    | Open an existing product category.                                         | The selected category is displayed.                                                                                                     |
| 2    | Inspect the category URL structure.                                        | The category identifier can be identified.                                                                                              |
| 3    | Replace the identifier with a valid-format identifier that does not exist. | The browser submits the modified request.                                                                                               |
| 4    | Inspect the application response.                                          | The application handles the nonexistent category gracefully, such as by displaying a controlled 404 response or an appropriate message. |
| 5    | Inspect the response for technical information.                            | No unhandled server error or sensitive internal information is exposed.                                                                 |

## 6. Product Customization

Requirement: REQ-003

### TC-PROD-001 — Verify product details display

| Field          | Details                        |
| -------------- | ------------------------------ |
| Test Case ID   | TC-PROD-001                    |
| Requirement ID | REQ-003                        |
| Module         | Product Customization          |
| Priority       | High                           |
| Test Type      | Functional, UI                 |
| Preconditions  | Pizza Margherita is available. |
| Test Data      | Pizza Margherita               |

| Step | Action                              | Expected Result                                                                       |
| ---- | ----------------------------------- | ------------------------------------------------------------------------------------- |
| 1    | Open the product catalog.           | The catalog is displayed.                                                             |
| 2    | Open Pizza Margherita.              | The corresponding product details page opens.                                         |
| 3    | Inspect the product information.    | The product name, image, description, and pricing information are displayed.          |
| 4    | Inspect the customization controls. | Configured sizes, toppings, drinks, quantity, and add-to-cart controls are available. |

### TC-PROD-002 — Verify product size selection

| Field          | Details                                                        |
| -------------- | -------------------------------------------------------------- |
| Test Case ID   | TC-PROD-002                                                    |
| Requirement ID | REQ-003                                                        |
| Module         | Product Customization                                          |
| Priority       | High                                                           |
| Test Type      | Functional, Data Validation                                    |
| Test Data      | Small: 22 RON; Medium: 28 RON; Large: 35 RON; La metru: 50 RON |
| Preconditions  | Pizza Margherita has the specified size prices configured.     |

| Step | Action                                           | Expected Result                                               |
| ---- | ------------------------------------------------ | ------------------------------------------------------------- |
| 1    | Open Pizza Margherita and clear optional extras. | The product customization controls are available.             |
| 2    | Select Small.                                    | Small is selected and its applicable base price is 22 RON.    |
| 3    | Select Medium.                                   | Medium is selected and its applicable base price is 28 RON.   |
| 4    | Select Large.                                    | Large is selected and its applicable base price is 35 RON.    |
| 5    | Select La metru.                                 | La metru is selected and its applicable base price is 50 RON. |
| 6    | Add one product to the empty cart.               | The cart contains the selected size at the applicable price.  |

### TC-PROD-003 — Verify additional topping selection

| Field          | Details                                                                        |
| -------------- | ------------------------------------------------------------------------------ |
| Test Case ID   | TC-PROD-003                                                                    |
| Requirement ID | REQ-003                                                                        |
| Module         | Product Customization                                                          |
| Priority       | High                                                                           |
| Test Type      | Functional                                                                     |
| Preconditions  | Pizza Margherita and its configured toppings are available. The cart is empty. |
| Test Data      | Medium: 28 RON; Mozzarella: 3 RON; Quantity: 1                                 |

| Step | Action                                  | Expected Result                                                                   |
| ---- | --------------------------------------- | --------------------------------------------------------------------------------- |
| 1    | Open Pizza Margherita.                  | The product details page is displayed.                                            |
| 2    | Select Medium.                          | The selected base price is 28 RON.                                                |
| 3    | Select additional mozzarella.           | Mozzarella is selected with a surcharge of 3 RON.                                 |
| 4    | Add the customized product to the cart. | The customized product is added successfully.                                     |
| 5    | Inspect the cart.                       | The selected topping is associated with the product and the item total is 31 RON. |

### TC-PROD-004 — Verify additional drink selection

| Field          | Details                                                           |
| -------------- | ----------------------------------------------------------------- |
| Test Case ID   | TC-PROD-004                                                       |
| Requirement ID | REQ-003                                                           |
| Module         | Product Customization                                             |
| Priority       | High                                                              |
| Test Type      | Functional                                                        |
| Preconditions  | The specified product and drink are available. The cart is empty. |
| Test Data      | Medium Margherita: 28 RON; Coca-Cola 0.5 L: 7 RON; Quantity: 1    |

| Step | Action                                              | Expected Result                                                       |
| ---- | --------------------------------------------------- | --------------------------------------------------------------------- |
| 1    | Open Pizza Margherita.                              | The product details page is displayed.                                |
| 2    | Select Medium.                                      | The selected base price is 28 RON.                                    |
| 3    | Select Coca-Cola 0.5 L without additional toppings. | The drink is selected with an applicable price of 7 RON.              |
| 4    | Add the product to the cart.                        | The selected configuration is added successfully.                     |
| 5    | Inspect the cart.                                   | The selected drink is included and the combined item total is 35 RON. |

### TC-PROD-005 — Verify customized product price calculation

| Field          | Details                                                                           |
| -------------- | --------------------------------------------------------------------------------- |
| Test Case ID   | TC-PROD-005                                                                       |
| Requirement ID | REQ-003, REQ-004                                                                  |
| Module         | Product Customization                                                             |
| Priority       | Critical                                                                          |
| Test Type      | Functional, Integration                                                           |
| Preconditions  | Reference prices are confirmed. The cart is empty and no discount applies.        |
| Test Data      | Medium Margherita: 28 RON; Mozzarella: 3 RON; Coca-Cola 0.5 L: 7 RON; Quantity: 1 |

| Step | Action                                       | Expected Result                                            |
| ---- | -------------------------------------------- | ---------------------------------------------------------- |
| 1    | Open Pizza Margherita.                       | The product details page is displayed.                     |
| 2    | Select Medium.                               | The applicable base price is 28 RON.                       |
| 3    | Select additional mozzarella.                | A surcharge of 3 RON applies.                              |
| 4    | Select Coca-Cola 0.5 L.                      | An additional charge of 7 RON applies.                     |
| 5    | Set the quantity to 1.                       | The selected quantity is 1.                                |
| 6    | Add the customized product to the cart.      | The selected configuration is added successfully.          |
| 7    | Inspect the item configuration and subtotal. | The configuration is preserved and the subtotal is 38 RON. |

Expected calculation: 28 + 3 + 7 = 38 RON.

### TC-PROD-006 — Verify minimum valid product quantity

| Field          | Details                                       |
| -------------- | --------------------------------------------- |
| Test Case ID   | TC-PROD-006                                   |
| Requirement ID | REQ-003                                       |
| Module         | Product Customization                         |
| Priority       | High                                          |
| Test Type      | Functional, Boundary                          |
| Test Technique | Boundary Value Analysis                       |
| Preconditions  | A product is available and the cart is empty. |
| Test Data      | Quantity: 1                                   |

| Step | Action                                | Expected Result                                         |
| ---- | ------------------------------------- | ------------------------------------------------------- |
| 1    | Open an available product.            | The product details page is displayed.                  |
| 2    | Select a valid product configuration. | The configuration is accepted.                          |
| 3    | Set the quantity to 1.                | The minimum valid quantity is accepted.                 |
| 4    | Add the product to the cart.          | One unit of the selected product is added successfully. |
| 5    | Inspect the cart quantity.            | The quantity is 1.                                      |

### TC-PROD-007 — Verify invalid product quantity handling

| Field          | Details                                           |
| -------------- | ------------------------------------------------- |
| Test Case ID   | TC-PROD-007                                       |
| Requirement ID | REQ-003, REQ-022                                  |
| Module         | Product Customization                             |
| Priority       | High                                              |
| Test Type      | Negative, Boundary                                |
| Test Technique | Boundary Value Analysis, Equivalence Partitioning |
| Preconditions  | A product is available and the cart is empty.     |
| Test Data      | Quantity: 0, -1, 1.5, alphabetic input            |

| Step | Action                                          | Expected Result                                                            |
| ---- | ----------------------------------------------- | -------------------------------------------------------------------------- |
| 1    | Open an available product.                      | The product details page is displayed.                                     |
| 2    | Attempt to set the quantity to 0.               | The invalid quantity is prevented or rejected.                             |
| 3    | Attempt to set the quantity to -1.              | The negative quantity is prevented or rejected.                            |
| 4    | Attempt to enter a fractional quantity.         | The invalid fractional quantity is prevented or rejected.                  |
| 5    | Attempt to enter alphabetic characters.         | Nonnumeric input is prevented or rejected.                                 |
| 6    | Attempt submission if the interface permits it. | No invalid quantity is added to the cart.                                  |
| 7    | Inspect the application response and cart.      | No invalid item, incorrect subtotal, or unhandled server error is present. |

Record input restrictions separately from server-side validation. If the interface prevents a value from being entered, do not claim that server-side validation has been verified.

## 7. Shopping Cart

Requirement: REQ-004

### TC-CART-001 — Verify adding a product to the shopping cart

| Field          | Details                                                   |
| -------------- | --------------------------------------------------------- |
| Test Case ID   | TC-CART-001                                               |
| Requirement ID | REQ-004                                                   |
| Module         | Shopping Cart                                             |
| Priority       | Critical                                                  |
| Test Type      | Functional, Smoke                                         |
| Preconditions  | The cart is empty and the reference product is available. |
| Test Data      | Medium Capriciosa: 45 RON; Quantity: 1; No extras         |

| Step | Action                                       | Expected Result                                                           |
| ---- | -------------------------------------------- | ------------------------------------------------------------------------- |
| 1    | Open Pizza Capriciosa.                       | The product details page is displayed.                                    |
| 2    | Select Medium and quantity 1 without extras. | The selected configuration is valid.                                      |
| 3    | Add the product to the cart.                 | The product is added successfully.                                        |
| 4    | Open the shopping cart.                      | The shopping cart is displayed.                                           |
| 5    | Inspect the cart contents.                   | The selected product, size, quantity, and subtotal of 45 RON are correct. |

### TC-CART-002 — Verify increasing product quantity

| Field          | Details                                                              |
| -------------- | -------------------------------------------------------------------- |
| Test Case ID   | TC-CART-002                                                          |
| Requirement ID | REQ-004                                                              |
| Module         | Shopping Cart                                                        |
| Priority       | Critical                                                             |
| Test Type      | Functional                                                           |
| Preconditions  | The cart contains one Medium Capriciosa without extras or discounts. |
| Test Data      | Unit price: 45 RON; Initial quantity: 1; Updated quantity: 2         |

| Step | Action                                                  | Expected Result                           |
| ---- | ------------------------------------------------------- | ----------------------------------------- |
| 1    | Open the shopping cart.                                 | The product is displayed with quantity 1. |
| 2    | Increase the quantity to 2 using the available control. | The updated quantity is accepted.         |
| 3    | Inspect the item subtotal.                              | The subtotal is 90 RON.                   |
| 4    | Inspect the cart merchandise subtotal.                  | The merchandise subtotal is 90 RON.       |

Expected calculation: 45 × 2 = 90 RON.

### TC-CART-003 — Verify decreasing product quantity

| Field          | Details                                                                       |
| -------------- | ----------------------------------------------------------------------------- |
| Test Case ID   | TC-CART-003                                                                   |
| Requirement ID | REQ-004                                                                       |
| Module         | Shopping Cart                                                                 |
| Priority       | High                                                                          |
| Test Type      | Functional, Boundary                                                          |
| Test Technique | Boundary Value Analysis                                                       |
| Preconditions  | The cart contains two units of Medium Capriciosa without extras or discounts. |
| Test Data      | Unit price: 45 RON; Initial quantity: 2; Updated quantity: 1                  |

| Step | Action                                 | Expected Result                     |
| ---- | -------------------------------------- | ----------------------------------- |
| 1    | Open the shopping cart.                | The product quantity is 2.          |
| 2    | Decrease the quantity to 1.            | The updated quantity is accepted.   |
| 3    | Inspect the item subtotal.             | The subtotal is 45 RON.             |
| 4    | Inspect the cart merchandise subtotal. | The merchandise subtotal is 45 RON. |

### TC-CART-004 — Verify removing a product from the cart

| Field          | Details                                |
| -------------- | -------------------------------------- |
| Test Case ID   | TC-CART-004                            |
| Requirement ID | REQ-004                                |
| Module         | Shopping Cart                          |
| Priority       | High                                   |
| Test Type      | Functional                             |
| Preconditions  | The cart contains exactly one product. |
| Test Data      | Any available cart item                |

| Step | Action                                        | Expected Result                                                                 |
| ---- | --------------------------------------------- | ------------------------------------------------------------------------------- |
| 1    | Open the shopping cart.                       | The product is displayed.                                                       |
| 2    | Select the available remove control.          | The removal action is processed.                                                |
| 3    | Inspect the cart contents.                    | The selected product is no longer present.                                      |
| 4    | Inspect the cart subtotal and item indicator. | The merchandise subtotal is zero and the item indicator reflects an empty cart. |

### TC-CART-005 — Verify subtotal calculation for multiple products

| Field          | Details                                                                   |
| -------------- | ------------------------------------------------------------------------- |
| Test Case ID   | TC-CART-005                                                               |
| Requirement ID | REQ-004                                                                   |
| Module         | Shopping Cart                                                             |
| Priority       | Critical                                                                  |
| Test Type      | Functional, Integration                                                   |
| Preconditions  | The cart is empty. Reference prices are confirmed and no discounts apply. |
| Test Data      | Medium Margherita: 28 RON × 2; Medium Capriciosa: 45 RON × 1              |

| Step | Action                                           | Expected Result                            |
| ---- | ------------------------------------------------ | ------------------------------------------ |
| 1    | Add two Medium Margherita pizzas without extras. | The first item subtotal is 56 RON.         |
| 2    | Add one Medium Capriciosa without extras.        | The second item subtotal is 45 RON.        |
| 3    | Open the shopping cart.                          | Both product configurations are displayed. |
| 4    | Inspect individual quantities and subtotals.     | Both item subtotals are correct.           |
| 5    | Inspect the cart merchandise subtotal.           | The merchandise subtotal is 101 RON.       |

Expected calculation: (28 × 2) + (45 × 1) = 101 RON.

Delivery fees and other applicable charges must be evaluated separately from the merchandise subtotal.

### TC-CART-006 — Verify empty shopping cart behavior

| Field          | Details                     |
| -------------- | --------------------------- |
| Test Case ID   | TC-CART-006                 |
| Requirement ID | REQ-004, REQ-006            |
| Module         | Shopping Cart               |
| Priority       | High                        |
| Test Type      | Negative, Functional        |
| Preconditions  | The shopping cart is empty. |
| Test Data      | Empty cart                  |

| Step | Action                                                    | Expected Result                               |
| ---- | --------------------------------------------------------- | --------------------------------------------- |
| 1    | Open the shopping cart.                                   | An appropriate empty-cart state is displayed. |
| 2    | Inspect the cart contents.                                | No products are displayed as cart items.      |
| 3    | Inspect available navigation controls.                    | The user can return to shopping.              |
| 4    | Attempt to proceed to checkout if a control is available. | An empty order cannot be completed.           |
| 5    | Inspect the application response.                         | No unhandled application error occurs.        |

### TC-CART-007 — Verify shopping cart persistence after page refresh

| Field          | Details                                                              |
| -------------- | -------------------------------------------------------------------- |
| Test Case ID   | TC-CART-007                                                          |
| Requirement ID | REQ-004                                                              |
| Module         | Shopping Cart                                                        |
| Priority       | High                                                                 |
| Test Type      | Functional, Regression                                               |
| Preconditions  | The cart contains a customized product in an active browser session. |
| Test Data      | Medium Margherita with mozzarella and Coca-Cola 0.5 L; Quantity: 1   |

| Step | Action                                                         | Expected Result                                                     |
| ---- | -------------------------------------------------------------- | ------------------------------------------------------------------- |
| 1    | Open the shopping cart.                                        | The configured product is displayed.                                |
| 2    | Record the product name, size, extras, quantity, and subtotal. | The current cart configuration is available for comparison.         |
| 3    | Refresh the browser page.                                      | The shopping cart reloads successfully.                             |
| 4    | Compare the cart contents with the recorded information.       | The product configuration, quantity, and subtotal remain unchanged. |
| 5    | Inspect the cart for duplicate items.                          | No unintended duplicate item has been created.                      |

## 8. Discount Codes

Requirement: REQ-005

### TC-DISC-001 — Verify application of a valid discount code

| Field          | Details                                                                                                  |
| -------------- | -------------------------------------------------------------------------------------------------------- |
| Test Case ID   | TC-DISC-001                                                                                              |
| Requirement ID | REQ-005                                                                                                  |
| Module         | Discount Codes                                                                                           |
| Priority       | High                                                                                                     |
| Test Type      | Functional                                                                                               |
| Test Technique | Equivalence Partitioning                                                                                 |
| Preconditions  | An active 10% percentage-based test discount is configured and all eligibility conditions are satisfied. |
| Test Data      | QA10; Merchandise subtotal: 100 RON; Discount: 10%                                                       |

| Step | Action                                                 | Expected Result                                |
| ---- | ------------------------------------------------------ | ---------------------------------------------- |
| 1    | Prepare a cart with a merchandise subtotal of 100 RON. | The merchandise subtotal is 100 RON.           |
| 2    | Enter the configured discount code QA10.               | The code is entered successfully.              |
| 3    | Apply the discount code.                               | The valid discount code is accepted.           |
| 4    | Inspect the discount amount.                           | The discount amount is 10 RON.                 |
| 5    | Inspect the discounted merchandise subtotal.           | The discounted merchandise subtotal is 90 RON. |

Expected calculation: 100 − (100 × 0.10) = 90 RON.

The discount code and reference subtotal are proposed test fixtures and must be prepared before execution.

### TC-DISC-002 — Verify handling of a nonexistent discount code

| Field          | Details                                                           |
| -------------- | ----------------------------------------------------------------- |
| Test Case ID   | TC-DISC-002                                                       |
| Requirement ID | REQ-005                                                           |
| Module         | Discount Codes                                                    |
| Priority       | High                                                              |
| Test Type      | Negative, Functional                                              |
| Test Technique | Equivalence Partitioning                                          |
| Preconditions  | The cart contains at least one product and no discount is active. |
| Test Data      | QA_INVALID_999, confirmed as nonexistent                          |

| Step | Action                               | Expected Result                                            |
| ---- | ------------------------------------ | ---------------------------------------------------------- |
| 1    | Open the shopping cart.              | The cart and its merchandise subtotal are displayed.       |
| 2    | Record the original subtotal.        | The original subtotal is available for comparison.         |
| 3    | Enter the nonexistent discount code. | The code is entered.                                       |
| 4    | Apply the code.                      | The invalid code is rejected with appropriate feedback.    |
| 5    | Inspect the merchandise subtotal.    | No discount is applied and the subtotal remains unchanged. |

### TC-DISC-003 — Verify handling of an expired discount code

| Field          | Details                                                               |
| -------------- | --------------------------------------------------------------------- |
| Test Case ID   | TC-DISC-003                                                           |
| Requirement ID | REQ-005                                                               |
| Module         | Discount Codes                                                        |
| Priority       | High                                                                  |
| Test Type      | Negative, Functional                                                  |
| Test Technique | Equivalence Partitioning                                              |
| Preconditions  | Discount expiration is supported and an expired test discount exists. |
| Test Data      | QA_EXPIRED; Expiration date earlier than the execution date           |

| Step | Action                                                    | Expected Result                                 |
| ---- | --------------------------------------------------------- | ----------------------------------------------- |
| 1    | Confirm that the test discount has expired.               | The discount is outside its validity period.    |
| 2    | Open a nonempty shopping cart without an active discount. | The original subtotal is displayed.             |
| 3    | Enter and apply the expired discount code.                | The expired discount is rejected.               |
| 4    | Inspect the application feedback.                         | An appropriate validation message is displayed. |
| 5    | Inspect the merchandise subtotal.                         | The subtotal remains unchanged.                 |

If discount expiration is not supported, review the requirement before assigning the execution status.

### TC-DISC-004 — Verify empty discount code submission

| Field          | Details                                                           |
| -------------- | ----------------------------------------------------------------- |
| Test Case ID   | TC-DISC-004                                                       |
| Requirement ID | REQ-005                                                           |
| Module         | Discount Codes                                                    |
| Priority       | Medium                                                            |
| Test Type      | Negative, Functional                                              |
| Preconditions  | The cart contains at least one product and no discount is active. |
| Test Data      | Empty discount code                                               |

| Step | Action                               | Expected Result                                           |
| ---- | ------------------------------------ | --------------------------------------------------------- |
| 1    | Open the shopping cart.              | The discount code field is available.                     |
| 2    | Leave the discount code field empty. | No discount code is entered.                              |
| 3    | Attempt to apply the discount.       | The empty submission is prevented or rejected gracefully. |
| 4    | Inspect the cart subtotal.           | No discount is applied.                                   |
| 5    | Inspect the application response.    | No unhandled application error occurs.                    |

### TC-DISC-005 — Verify repeated application of the same discount code

| Field          | Details                                                                                        |
| -------------- | ---------------------------------------------------------------------------------------------- |
| Test Case ID   | TC-DISC-005                                                                                    |
| Requirement ID | REQ-005, REQ-004                                                                               |
| Module         | Discount Codes                                                                                 |
| Priority       | High                                                                                           |
| Test Type      | Functional, Negative                                                                           |
| Preconditions  | A valid 10% test discount exists and repeated application must not compound the same discount. |
| Test Data      | QA10; Merchandise subtotal: 100 RON                                                            |

| Step | Action                                                 | Expected Result                                                                  |
| ---- | ------------------------------------------------------ | -------------------------------------------------------------------------------- |
| 1    | Prepare a cart with a merchandise subtotal of 100 RON. | The original subtotal is 100 RON.                                                |
| 2    | Apply the valid discount code.                         | The discounted merchandise subtotal is 90 RON.                                   |
| 3    | Attempt to apply the same code again.                  | The application prevents duplicate application or retains the existing discount. |
| 4    | Inspect the discount amount.                           | The total discount remains 10 RON.                                               |
| 5    | Inspect the discounted merchandise subtotal.           | The subtotal remains 90 RON.                                                     |

## 9. Checkout

Requirement: REQ-006

### TC-CHK-001 — Verify checkout page accessibility

| Field          | Details                                                |
| -------------- | ------------------------------------------------------ |
| Test Case ID   | TC-CHK-001                                             |
| Requirement ID | REQ-006                                                |
| Module         | Checkout                                               |
| Priority       | Critical                                               |
| Test Type      | Functional, Smoke                                      |
| Preconditions  | The shopping cart contains at least one valid product. |
| Test Data      | Medium Capriciosa; Quantity: 1                         |

| Step | Action                                    | Expected Result                                             |
| ---- | ----------------------------------------- | ----------------------------------------------------------- |
| 1    | Open the shopping cart.                   | The selected product is displayed.                          |
| 2    | Select the checkout control.              | The checkout page opens successfully.                       |
| 3    | Inspect the customer information section. | The applicable customer information fields are available.   |
| 4    | Inspect the order summary.                | The selected product and pricing information are displayed. |
| 5    | Inspect available payment methods.        | Configured payment methods are available.                   |

### TC-CHK-002 — Verify valid customer information entry

| Field          | Details                                                                                               |
| -------------- | ----------------------------------------------------------------------------------------------------- |
| Test Case ID   | TC-CHK-002                                                                                            |
| Requirement ID | REQ-006                                                                                               |
| Module         | Checkout                                                                                              |
| Priority       | Critical                                                                                              |
| Test Type      | Functional                                                                                            |
| Test Technique | Equivalence Partitioning                                                                              |
| Preconditions  | A nonempty cart and valid test customer data are available.                                           |
| Test Data      | QA Test Customer; <qa.customer@example.com>; Controlled test phone number; Fictional delivery address |

| Step | Action                                                      | Expected Result                                                                   |
| ---- | ----------------------------------------------------------- | --------------------------------------------------------------------------------- |
| 1    | Open the checkout page.                                     | The customer information form is displayed.                                       |
| 2    | Enter the test customer name.                               | The valid name is accepted by the field.                                          |
| 3    | Enter the test email address.                               | The email field accepts the valid format.                                         |
| 4    | Enter the controlled test phone number.                     | The phone field accepts the valid format.                                         |
| 5    | Select delivery and complete the applicable address fields. | The required delivery information can be entered.                                 |
| 6    | Inspect the completed form without submitting the order.    | The entered information remains visible and no premature order submission occurs. |

Final server-side acceptance of valid customer information will be verified during TC-COD-002.

### TC-CHK-003 — Verify mandatory checkout field validation

| Field          | Details                                                                          |
| -------------- | -------------------------------------------------------------------------------- |
| Test Case ID   | TC-CHK-003                                                                       |
| Requirement ID | REQ-006                                                                          |
| Module         | Checkout                                                                         |
| Priority       | High                                                                             |
| Test Type      | Negative, Functional                                                             |
| Test Technique | Equivalence Partitioning                                                         |
| Preconditions  | A nonempty cart is available and mandatory checkout fields have been identified. |
| Test Data      | Empty mandatory fields                                                           |

| Step | Action                                                   | Expected Result                                                           |
| ---- | -------------------------------------------------------- | ------------------------------------------------------------------------- |
| 1    | Open the checkout page.                                  | The checkout form is displayed.                                           |
| 2    | Complete all required fields except one mandatory field. | The selected mandatory field remains empty.                               |
| 3    | Select cash on delivery and attempt order submission.    | Submission is prevented or rejected with appropriate validation feedback. |
| 4    | Verify that no order was created.                        | No order is created for the invalid submission.                           |
| 5    | Repeat independently for each remaining mandatory field. | Each missing mandatory field is handled appropriately.                    |

Record the result of each field validation separately.

### TC-CHK-004 — Verify invalid email address validation

| Field          | Details                                                          |
| -------------- | ---------------------------------------------------------------- |
| Test Case ID   | TC-CHK-004                                                       |
| Requirement ID | REQ-006                                                          |
| Module         | Checkout                                                         |
| Priority       | High                                                             |
| Test Type      | Negative, Functional                                             |
| Test Technique | Equivalence Partitioning                                         |
| Preconditions  | The checkout page is accessible and an email field is available. |
| Test Data      | qa.customer; qa@; @example.com                                   |

| Step | Action                                                       | Expected Result                                                   |
| ---- | ------------------------------------------------------------ | ----------------------------------------------------------------- |
| 1    | Complete the checkout form using valid test data.            | All applicable customer information is entered.                   |
| 2    | Replace the email address with an invalid test value.        | The invalid value is entered or prevented by the interface.       |
| 3    | Attempt order submission using cash on delivery.             | The invalid email address is rejected or submission is prevented. |
| 4    | Verify that no order was created.                            | No order is created for the invalid submission.                   |
| 5    | Repeat independently for the remaining invalid email values. | Each invalid email format is handled appropriately.               |

Browser-level validation and server-side validation must be recorded separately.

### TC-CHK-005 — Verify checkout order total consistency

| Field          | Details                                                               |
| -------------- | --------------------------------------------------------------------- |
| Test Case ID   | TC-CHK-005                                                            |
| Requirement ID | REQ-006, REQ-004, REQ-005                                             |
| Module         | Checkout                                                              |
| Priority       | Critical                                                              |
| Test Type      | Functional, Integration                                               |
| Preconditions  | Reference product prices are confirmed and applicable fees are known. |
| Test Data      | Medium Margherita: 28 RON × 2; Medium Capriciosa: 45 RON × 1          |

| Step | Action                                                        | Expected Result                                                                                   |
| ---- | ------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- |
| 1    | Prepare the cart using the specified products and quantities. | The merchandise subtotal is 101 RON.                                                              |
| 2    | Record any applicable discount and delivery charges.          | All pricing components are available for comparison.                                              |
| 3    | Navigate to checkout.                                         | The checkout page opens successfully.                                                             |
| 4    | Compare the product names and quantities with the cart.       | The order summary matches the cart contents.                                                      |
| 5    | Compare the merchandise subtotal.                             | The merchandise subtotal remains 101 RON.                                                         |
| 6    | Verify the final payable amount.                              | The final amount equals the merchandise subtotal minus applicable discounts plus applicable fees. |

Expected merchandise subtotal: (28 × 2) + 45 = 101 RON.

### TC-CHK-006 — Verify checkout form visual consistency

| Field          | Details                                                 |
| -------------- | ------------------------------------------------------- |
| Test Case ID   | TC-CHK-006                                              |
| Requirement ID | REQ-006, REQ-021                                        |
| Module         | Checkout                                                |
| Priority       | Medium                                                  |
| Test Type      | UI, Usability, Exploratory                              |
| Test Technique | Checklist-Based Testing                                 |
| Preconditions  | The checkout page is accessible.                        |
| Test Data      | Desktop viewport: 1366 × 768 pixels; Browser zoom: 100% |

| Step | Action                                                            | Expected Result                                                                                   |
| ---- | ----------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- |
| 1    | Open the checkout page at the specified viewport.                 | The checkout form is displayed.                                                                   |
| 2    | Inspect the name, email, phone, and address fields.               | All applicable fields are visible and usable.                                                     |
| 3    | Compare field widths, alignment, spacing, and background styling. | Comparable input fields follow a consistent visual design unless an intentional exception exists. |
| 4    | Navigate between fields using the keyboard.                       | Input focus is visible and navigation is logical.                                                 |
| 5    | Enter valid test data into the fields.                            | Entered values remain readable and controls remain accessible.                                    |
| 6    | Record any visual inconsistencies.                                | No unintended visual inconsistency affects the form.                                              |

Visual differences must be investigated against the intended design before being classified as confirmed defects.

## 10. Cash on Delivery

Requirement: REQ-007

### TC-COD-001 — Verify cash on delivery selection

| Field          | Details                                                       |
| -------------- | ------------------------------------------------------------- |
| Test Case ID   | TC-COD-001                                                    |
| Requirement ID | REQ-007                                                       |
| Module         | Cash on Delivery                                              |
| Priority       | Critical                                                      |
| Test Type      | Functional                                                    |
| Preconditions  | A nonempty cart is available and cash on delivery is enabled. |
| Test Data      | Cash on delivery payment method                               |

| Step | Action                       | Expected Result                                                       |
| ---- | ---------------------------- | --------------------------------------------------------------------- |
| 1    | Open the checkout page.      | Available payment methods are displayed.                              |
| 2    | Select cash on delivery.     | Cash on delivery becomes the selected payment method.                 |
| 3    | Inspect the payment section. | Online card details are not required for the selected payment method. |
| 4    | Inspect the order summary.   | The applicable payable amount remains correct.                        |

### TC-COD-002 — Verify successful cash on delivery order placement

| Field          | Details                                                                                                   |
| -------------- | --------------------------------------------------------------------------------------------------------- |
| Test Case ID   | TC-COD-002                                                                                                |
| Requirement ID | REQ-007, REQ-006, REQ-015                                                                                 |
| Module         | Cash on Delivery                                                                                          |
| Priority       | Critical                                                                                                  |
| Test Type      | Functional, End-to-End                                                                                    |
| Preconditions  | The local test environment is available, the cart is nonempty, and outbound notifications are controlled. |
| Test Data      | Medium Capriciosa: 45 RON; Quantity: 1; Dedicated test customer data; Cash on delivery                    |

| Step | Action                                              | Expected Result                                                                                                   |
| ---- | --------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| 1    | Prepare the shopping cart.                          | The selected product and merchandise subtotal are correct.                                                        |
| 2    | Open the checkout page.                             | The checkout form and order summary are displayed.                                                                |
| 3    | Complete all mandatory fields with valid test data. | The required customer information is entered.                                                                     |
| 4    | Select cash on delivery.                            | The payment method is selected.                                                                                   |
| 5    | Submit the order once.                              | The order is created successfully.                                                                                |
| 6    | Inspect the order confirmation.                     | A valid order reference and confirmation information are displayed.                                               |
| 7    | Verify the order in Django Admin.                   | Exactly one corresponding order exists with the correct products, quantities, payment method, and payable amount. |
| 8    | Inspect the initial order status.                   | The order has the configured initial status and is not incorrectly marked as paid online.                         |

### TC-COD-003 — Verify duplicate order prevention

| Field          | Details                                                                        |
| -------------- | ------------------------------------------------------------------------------ |
| Test Case ID   | TC-COD-003                                                                     |
| Requirement ID | REQ-007, REQ-006                                                               |
| Module         | Cash on Delivery                                                               |
| Priority       | Critical                                                                       |
| Test Type      | Negative, Integration                                                          |
| Preconditions  | The local test environment is available and a valid checkout form is prepared. |
| Test Data      | One intended cash on delivery order                                            |

| Step | Action                                                             | Expected Result                                        |
| ---- | ------------------------------------------------------------------ | ------------------------------------------------------ |
| 1    | Record the current test order count.                               | A baseline order count is available.                   |
| 2    | Prepare a valid cash on delivery order.                            | The order is ready for submission.                     |
| 3    | Rapidly activate the order submission control twice, if permitted. | Duplicate processing is prevented.                     |
| 4    | Inspect the order confirmation.                                    | A successful order confirmation is displayed.          |
| 5    | Refresh the confirmation page.                                     | Refreshing does not create another order.              |
| 6    | Verify the order count and corresponding records in Django Admin.  | Exactly one order exists for the intended transaction. |

Perform this test only in the controlled local environment. Record double-submission and confirmation-page refresh results separately.

### TC-COD-004 — Verify cart clearance after successful order placement

| Field          | Details                                                                        |
| -------------- | ------------------------------------------------------------------------------ |
| Test Case ID   | TC-COD-004                                                                     |
| Requirement ID | REQ-007, REQ-004                                                               |
| Module         | Cash on Delivery                                                               |
| Priority       | High                                                                           |
| Test Type      | Functional, Integration                                                        |
| Preconditions  | A valid cash on delivery order can be completed in the local test environment. |
| Test Data      | A nonempty shopping cart                                                       |

| Step | Action                                             | Expected Result                                                      |
| ---- | -------------------------------------------------- | -------------------------------------------------------------------- |
| 1    | Prepare a shopping cart containing valid products. | The cart contains the selected products.                             |
| 2    | Complete a valid cash on delivery order.           | The order is created successfully.                                   |
| 3    | Return to the shopping cart.                       | The shopping cart is accessible.                                     |
| 4    | Inspect the cart contents.                         | Products belonging to the completed order are no longer in the cart. |
| 5    | Inspect the cart indicator.                        | The indicator reflects an empty cart.                                |
| 6    | Refresh the shopping cart.                         | The completed order items do not reappear.                           |

## 11. Stripe Payments

Requirement: REQ-008

### TC-PAY-001 — Verify online payment selection

| Field          | Details                                                              |
| -------------- | -------------------------------------------------------------------- |
| Test Case ID   | TC-PAY-001                                                           |
| Requirement ID | REQ-008                                                              |
| Module         | Stripe Payments                                                      |
| Priority       | Critical                                                             |
| Test Type      | Functional, Integration                                              |
| Preconditions  | Stripe test mode is configured and the cart contains valid products. |
| Test Data      | Online card payment                                                  |

| Step | Action                                      | Expected Result                                             |
| ---- | ------------------------------------------- | ----------------------------------------------------------- |
| 1    | Open the checkout page.                     | Available payment methods are displayed.                    |
| 2    | Select online card payment.                 | Online payment becomes the selected payment method.         |
| 3    | Complete the required customer information. | Valid test customer information is accepted.                |
| 4    | Continue to payment.                        | The configured Stripe payment interface opens successfully. |
| 5    | Verify the payment environment.             | The transaction is operating in Stripe test mode.           |

### TC-PAY-002 — Verify successful Stripe test payment

| Field          | Details                                                                                         |
| -------------- | ----------------------------------------------------------------------------------------------- |
| Test Case ID   | TC-PAY-002                                                                                      |
| Requirement ID | REQ-008, REQ-006                                                                                |
| Module         | Stripe Payments                                                                                 |
| Priority       | Critical                                                                                        |
| Test Type      | Functional, Integration, End-to-End                                                             |
| Preconditions  | Stripe test mode is configured and a valid test order is prepared.                              |
| Test Data      | Stripe test card: 4242 4242 4242 4242; Future expiration date; Any valid-format three-digit CVC |

| Step | Action                                                  | Expected Result                                                                                       |
| ---- | ------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| 1    | Prepare a valid shopping cart.                          | The cart contains the selected products.                                                              |
| 2    | Complete checkout using fictional customer information. | The checkout information is accepted.                                                                 |
| 3    | Select online payment and continue.                     | The Stripe test payment interface opens.                                                              |
| 4    | Enter the successful Stripe test card information.      | The test payment details are accepted.                                                                |
| 5    | Submit the payment once.                                | Stripe reports a successful test payment.                                                             |
| 6    | Return to the application.                              | An appropriate order confirmation is displayed.                                                       |
| 7    | Verify the transaction in the Stripe test dashboard.    | A successful test transaction exists for the expected amount and currency.                            |
| 8    | Verify the corresponding order in Django Admin.         | The order payment state reflects the successful transaction according to the implemented integration. |

No real payment credentials or live financial transactions may be used.

### TC-PAY-003 — Verify declined Stripe test payment

| Field          | Details                                                            |
| -------------- | ------------------------------------------------------------------ |
| Test Case ID   | TC-PAY-003                                                         |
| Requirement ID | REQ-008                                                            |
| Module         | Stripe Payments                                                    |
| Priority       | Critical                                                           |
| Test Type      | Negative, Integration                                              |
| Test Technique | Equivalence Partitioning                                           |
| Preconditions  | Stripe test mode is configured and a valid test order is prepared. |
| Test Data      | Stripe generic decline test card: 4000 0000 0000 0002              |

| Step | Action                                    | Expected Result                                                      |
| ---- | ----------------------------------------- | -------------------------------------------------------------------- |
| 1    | Prepare a valid online payment order.     | The payment workflow is available.                                   |
| 2    | Continue to the Stripe payment interface. | The test payment interface opens.                                    |
| 3    | Enter the decline test card information.  | The test payment information can be submitted.                       |
| 4    | Submit the payment.                       | Stripe rejects the payment and displays appropriate feedback.        |
| 5    | Inspect the application and order state.  | The unsuccessful payment is not recorded as a successful payment.    |
| 6    | Inspect the available recovery options.   | The customer can retry or return to an appropriate application page. |

### TC-PAY-004 — Verify online payment cancellation

| Field          | Details                                              |
| -------------- | ---------------------------------------------------- |
| Test Case ID   | TC-PAY-004                                           |
| Requirement ID | REQ-008                                              |
| Module         | Stripe Payments                                      |
| Priority       | High                                                 |
| Test Type      | Functional, Negative                                 |
| Preconditions  | An unpaid Stripe test checkout session is available. |
| Test Data      | Cancelled payment session                            |

| Step | Action                                                                   | Expected Result                                                                              |
| ---- | ------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------- |
| 1    | Prepare a valid online payment order.                                    | The order is ready for payment.                                                              |
| 2    | Continue to the Stripe payment interface.                                | The payment interface opens successfully.                                                    |
| 3    | Cancel or leave the payment workflow using the available return control. | The payment is not completed.                                                                |
| 4    | Inspect the application response.                                        | The customer returns to an appropriate application page.                                     |
| 5    | Verify the corresponding order state.                                    | The cancelled transaction is not recorded as successfully paid.                              |
| 6    | Inspect the recovery options.                                            | The customer can continue shopping or restart payment according to the implemented workflow. |

### TC-PAY-005 — Verify Stripe payment amount consistency

| Field          | Details                                                                         |
| -------------- | ------------------------------------------------------------------------------- |
| Test Case ID   | TC-PAY-005                                                                      |
| Requirement ID | REQ-008, REQ-006                                                                |
| Module         | Stripe Payments                                                                 |
| Priority       | Critical                                                                        |
| Test Type      | Functional, Integration, Data Validation                                        |
| Preconditions  | Stripe test mode is configured and all applicable pricing components are known. |
| Test Data      | Medium Capriciosa: 45 RON; Quantity: 2; Merchandise subtotal: 90 RON            |

| Step | Action                                                          | Expected Result                                                 |
| ---- | --------------------------------------------------------------- | --------------------------------------------------------------- |
| 1    | Prepare the specified shopping cart.                            | The merchandise subtotal is 90 RON.                             |
| 2    | Open checkout and record the final payable amount and currency. | The expected payment amount is available.                       |
| 3    | Select online payment and continue.                             | The Stripe test payment interface opens.                        |
| 4    | Compare the Stripe amount with the checkout amount.             | The amount and currency match the application checkout summary. |
| 5    | Inspect any available transaction breakdown.                    | Discounts and applicable charges are represented correctly.     |

### TC-PAY-006 — Verify duplicate payment processing prevention

| Field          | Details                                                                  |
| -------------- | ------------------------------------------------------------------------ |
| Test Case ID   | TC-PAY-006                                                               |
| Requirement ID | REQ-008                                                                  |
| Module         | Stripe Payments                                                          |
| Priority       | Critical                                                                 |
| Test Type      | Negative, Integration                                                    |
| Preconditions  | Stripe test mode is configured and a controlled test order is available. |
| Test Data      | One intended successful test payment                                     |

| Step | Action                                                 | Expected Result                                                             |
| ---- | ------------------------------------------------------ | --------------------------------------------------------------------------- |
| 1    | Complete one successful Stripe test payment.           | A successful test transaction is recorded.                                  |
| 2    | Record the order reference and transaction identifier. | The original transaction can be identified.                                 |
| 3    | Refresh the application confirmation page.             | No additional payment is initiated.                                         |
| 4    | Revisit the confirmation URL in the same test session. | The completed payment is not processed again.                               |
| 5    | Inspect the Stripe test dashboard.                     | No unintended duplicate successful payment exists.                          |
| 6    | Inspect the corresponding application order.           | The original order remains consistent without duplicate payment processing. |

This test covers repeated confirmation-page access. Full payment idempotency and webhook replay testing require separate integration analysis.

### TC-PAY-007 — Verify unauthorized payment initiation prevention

| Field          | Details                                                                                                |
| -------------- | ------------------------------------------------------------------------------------------------------ |
| Test Case ID   | TC-PAY-007                                                                                             |
| Requirement ID | REQ-008, REQ-015, REQ-022                                                                              |
| Module         | Stripe Payments                                                                                        |
| Priority       | Critical                                                                                               |
| Test Type      | Negative, Security, Regression                                                                         |
| Test Technique | Equivalence Partitioning                                                                               |
| Preconditions  | Stripe test mode is configured. An unpaid online order belonging to a registered test customer exists. |
| Test Data      | Existing online order reference; Unauthenticated browser session; Separate authenticated test customer |

| Step | Action                                                                     | Expected Result                                                                    |
| ---- | -------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| 1    | Identify an unpaid online order belonging to Customer A.                   | The order reference is available.                                                  |
| 2    | Open an independent unauthenticated browser session.                       | Customer A's authorization is not available.                                       |
| 3    | Navigate directly to the payment initiation URL for Customer A's order.    | The application returns HTTP 404.                                                  |
| 4    | Inspect the application response.                                          | No private order information is disclosed and no Stripe Checkout redirect occurs.  |
| 5    | Repeat the request using an authenticated session belonging to Customer B. | The application returns HTTP 404 and unauthorized payment initiation is prevented. |

Perform this test exclusively in the isolated QA environment using Stripe test mode.

### TC-PAY-008 — Verify unauthorized payment confirmation access prevention

| Field          | Details                                                                                                       |
| -------------- | ------------------------------------------------------------------------------------------------------------- |
| Test Case ID   | TC-PAY-008                                                                                                    |
| Requirement ID | REQ-008, REQ-015, REQ-022                                                                                     |
| Module         | Stripe Payments                                                                                               |
| Priority       | Critical                                                                                                      |
| Test Type      | Negative, Security, Regression                                                                                |
| Test Technique | Equivalence Partitioning                                                                                      |
| Preconditions  | Dedicated unpaid and paid online test orders belonging to Customer A are available.                           |
| Test Data      | Unpaid online order; Paid online order; Unauthenticated browser session; Separate authenticated test customer |

| Step | Action                                                                                        | Expected Result                                           |
| ---- | --------------------------------------------------------------------------------------------- | --------------------------------------------------------- |
| 1    | Record the payment status of the dedicated test orders.                                       | The original payment states are available for comparison. |
| 2    | Open an independent unauthenticated browser session.                                          | Customer A's authorization is not available.              |
| 3    | Navigate directly to the unpaid order's payment confirmation URL without a Stripe session ID. | The application returns HTTP 404.                         |
| 4    | Repeat the request for the paid online order.                                                 | The application returns HTTP 404.                         |
| 5    | Repeat the unauthorized requests using an authenticated session belonging to Customer B.      | Unauthorized access is prevented with HTTP 404.           |
| 6    | Inspect the application responses.                                                            | No private customer or order information is disclosed.    |
| 7    | Verify the stored payment status of both orders.                                              | The original payment states remain unchanged.             |

This test covers payment confirmation endpoint authorization. Comprehensive Stripe session manipulation, webhook replay, and payment idempotency testing require separate test cases.

## 12. User Registration

Requirement: REQ-009

### TC-REG-001 — Verify successful user registration

| Field          | Details                                                                |
| -------------- | ---------------------------------------------------------------------- |
| Test Case ID   | TC-REG-001                                                             |
| Requirement ID | REQ-009                                                                |
| Module         | User Registration                                                      |
| Priority       | High                                                                   |
| Test Type      | Functional                                                             |
| Preconditions  | The user is logged out and unique test account data is available.      |
| Test Data      | Unique QA username; Controlled test email address; Valid test password |

| Step | Action                                             | Expected Result                                                                  |
| ---- | -------------------------------------------------- | -------------------------------------------------------------------------------- |
| 1    | Open the registration page.                        | The registration form is displayed.                                              |
| 2    | Complete all required fields with valid test data. | The registration information is accepted.                                        |
| 3    | Enter matching valid passwords.                    | The password fields contain matching values.                                     |
| 4    | Submit the registration form.                      | The registration request is processed successfully.                              |
| 5    | Complete email verification if required.           | The account becomes available according to the configured registration workflow. |
| 6    | Verify the account in Django Admin.                | Exactly one corresponding user account exists.                                   |
| 7    | Attempt to log in using the new account.           | Authentication succeeds when all account activation requirements are satisfied.  |

### TC-REG-002 — Verify duplicate username validation

| Field          | Details                                                          |
| -------------- | ---------------------------------------------------------------- |
| Test Case ID   | TC-REG-002                                                       |
| Requirement ID | REQ-009                                                          |
| Module         | User Registration                                                |
| Priority       | High                                                             |
| Test Type      | Negative, Functional                                             |
| Test Technique | Equivalence Partitioning                                         |
| Preconditions  | A dedicated test account already exists. The user is logged out. |
| Test Data      | Existing QA username; Different valid test email address         |

| Step | Action                                                                   | Expected Result                                               |
| ---- | ------------------------------------------------------------------------ | ------------------------------------------------------------- |
| 1    | Open the registration page.                                              | The registration form is displayed.                           |
| 2    | Enter an existing username and otherwise valid registration information. | The form is prepared for submission.                          |
| 3    | Submit the registration form.                                            | The duplicate username is rejected with appropriate feedback. |
| 4    | Inspect the user records in Django Admin.                                | No duplicate user account is created.                         |

### TC-REG-003 — Verify invalid registration email handling

| Field          | Details                                                                   |
| -------------- | ------------------------------------------------------------------------- |
| Test Case ID   | TC-REG-003                                                                |
| Requirement ID | REQ-009                                                                   |
| Module         | User Registration                                                         |
| Priority       | High                                                                      |
| Test Type      | Negative, Functional                                                      |
| Test Technique | Equivalence Partitioning                                                  |
| Preconditions  | The user is logged out and the registration form contains an email field. |
| Test Data      | qa.customer; qa@; @example.com                                            |

| Step | Action                                                           | Expected Result                                                   |
| ---- | ---------------------------------------------------------------- | ----------------------------------------------------------------- |
| 1    | Open the registration page.                                      | The registration form is displayed.                               |
| 2    | Complete all fields with valid test data except the email field. | The form is prepared for email validation.                        |
| 3    | Enter an invalid email address.                                  | The invalid value is entered or prevented by the interface.       |
| 4    | Attempt registration.                                            | The invalid email address is rejected or submission is prevented. |
| 5    | Verify that no account was created.                              | No account exists for the invalid registration attempt.           |
| 6    | Repeat independently for the remaining invalid email values.     | Each invalid format is handled appropriately.                     |

### TC-REG-004 — Verify password confirmation mismatch

| Field          | Details                                               |
| -------------- | ----------------------------------------------------- |
| Test Case ID   | TC-REG-004                                            |
| Requirement ID | REQ-009                                               |
| Module         | User Registration                                     |
| Priority       | High                                                  |
| Test Type      | Negative, Functional                                  |
| Preconditions  | The registration form requires password confirmation. |
| Test Data      | Two different valid-format test passwords             |

| Step | Action                                                          | Expected Result                                                |
| ---- | --------------------------------------------------------------- | -------------------------------------------------------------- |
| 1    | Open the registration page.                                     | The registration form is displayed.                            |
| 2    | Complete the required account information.                      | Valid account information is entered.                          |
| 3    | Enter different values in the password and confirmation fields. | The password values do not match.                              |
| 4    | Submit the registration form.                                   | Registration is rejected with appropriate validation feedback. |
| 5    | Verify the user records.                                        | No account is created for the invalid submission.              |

### TC-REG-005 — Verify password policy validation

| Field          | Details                                                                                     |
| -------------- | ------------------------------------------------------------------------------------------- |
| Test Case ID   | TC-REG-005                                                                                  |
| Requirement ID | REQ-009, REQ-022                                                                            |
| Module         | User Registration                                                                           |
| Priority       | High                                                                                        |
| Test Type      | Negative, Security                                                                          |
| Test Technique | Boundary Value Analysis, Equivalence Partitioning                                           |
| Preconditions  | The configured password validators and minimum password length have been identified.        |
| Test Data      | Password below minimum length; Common password; Entirely numeric password, where prohibited |

| Step | Action                                                                       | Expected Result                                      |
| ---- | ---------------------------------------------------------------------------- | ---------------------------------------------------- |
| 1    | Identify the configured password validation rules.                           | The applicable password policy is documented.        |
| 2    | Open the registration page.                                                  | The registration form is displayed.                  |
| 3    | Enter otherwise valid account information.                                   | The account information is accepted.                 |
| 4    | Enter a matching password and confirmation that violate one configured rule. | The invalid password is ready for validation.        |
| 5    | Attempt registration.                                                        | The password is rejected with appropriate feedback.  |
| 6    | Verify that no account was created.                                          | The invalid registration does not create an account. |
| 7    | Repeat independently for each applicable password rule.                      | Every tested policy violation is handled correctly.  |

Record the result of each configured password rule separately.

### TC-REG-006 — Verify mandatory registration fields

| Field          | Details                                             |
| -------------- | --------------------------------------------------- |
| Test Case ID   | TC-REG-006                                          |
| Requirement ID | REQ-009                                             |
| Module         | User Registration                                   |
| Priority       | High                                                |
| Test Type      | Negative, Functional                                |
| Test Technique | Equivalence Partitioning                            |
| Preconditions  | Mandatory registration fields have been identified. |
| Test Data      | Empty mandatory field                               |

| Step | Action                                                   | Expected Result                                                |
| ---- | -------------------------------------------------------- | -------------------------------------------------------------- |
| 1    | Open the registration page.                              | The registration form is displayed.                            |
| 2    | Complete all mandatory fields except one.                | The selected mandatory field remains empty.                    |
| 3    | Attempt registration.                                    | Submission is prevented or rejected with appropriate feedback. |
| 4    | Verify the user records.                                 | No account is created for the invalid submission.              |
| 5    | Repeat independently for each remaining mandatory field. | Each mandatory field is validated appropriately.               |

## 13. Traditional Login and Logout

Requirement: REQ-010

### TC-AUTH-001 — Verify successful traditional login

| Field          | Details                                                             |
| -------------- | ------------------------------------------------------------------- |
| Test Case ID   | TC-AUTH-001                                                         |
| Requirement ID | REQ-010                                                             |
| Module         | Authentication                                                      |
| Priority       | Critical                                                            |
| Test Type      | Functional, Smoke                                                   |
| Preconditions  | An active dedicated test account exists and the user is logged out. |
| Test Data      | Valid QA username and password                                      |

| Step | Action                              | Expected Result                            |
| ---- | ----------------------------------- | ------------------------------------------ |
| 1    | Open the login page.                | The login form is displayed.               |
| 2    | Enter the valid username.           | The username is accepted by the field.     |
| 3    | Enter the valid password.           | The password is entered and masked.        |
| 4    | Submit the login form.              | Authentication succeeds.                   |
| 5    | Inspect the application navigation. | The authenticated user state is displayed. |
| 6    | Open an authenticated-user feature. | The authorized feature is accessible.      |

### TC-AUTH-002 — Verify login with an incorrect password

| Field          | Details                                                             |
| -------------- | ------------------------------------------------------------------- |
| Test Case ID   | TC-AUTH-002                                                         |
| Requirement ID | REQ-010, REQ-022                                                    |
| Module         | Authentication                                                      |
| Priority       | High                                                                |
| Test Type      | Negative, Security                                                  |
| Test Technique | Equivalence Partitioning                                            |
| Preconditions  | An active dedicated test account exists and the user is logged out. |
| Test Data      | Valid QA username; Incorrect password                               |

| Step | Action                                           | Expected Result                                                                          |
| ---- | ------------------------------------------------ | ---------------------------------------------------------------------------------------- |
| 1    | Open the login page.                             | The login form is displayed.                                                             |
| 2    | Enter the valid username and incorrect password. | The credentials are entered.                                                             |
| 3    | Submit the login form.                           | Authentication is rejected.                                                              |
| 4    | Inspect the application feedback.                | An appropriate authentication error is displayed without exposing sensitive information. |
| 5    | Inspect the authentication state.                | The user remains unauthenticated.                                                        |

### TC-AUTH-003 — Verify login with a nonexistent username

| Field          | Details                                                      |
| -------------- | ------------------------------------------------------------ |
| Test Case ID   | TC-AUTH-003                                                  |
| Requirement ID | REQ-010, REQ-022                                             |
| Module         | Authentication                                               |
| Priority       | High                                                         |
| Test Type      | Negative, Security                                           |
| Test Technique | Equivalence Partitioning                                     |
| Preconditions  | The user is logged out and the test username does not exist. |
| Test Data      | Nonexistent QA username; Arbitrary test password             |

| Step | Action                                            | Expected Result                                |
| ---- | ------------------------------------------------- | ---------------------------------------------- |
| 1    | Open the login page.                              | The login form is displayed.                   |
| 2    | Enter the nonexistent username and test password. | The credentials are entered.                   |
| 3    | Submit the login form.                            | Authentication is rejected.                    |
| 4    | Inspect the authentication feedback.              | No sensitive account information is disclosed. |
| 5    | Inspect the authentication state.                 | The user remains unauthenticated.              |

### TC-AUTH-004 — Verify empty login credentials

| Field          | Details                                                          |
| -------------- | ---------------------------------------------------------------- |
| Test Case ID   | TC-AUTH-004                                                      |
| Requirement ID | REQ-010                                                          |
| Module         | Authentication                                                   |
| Priority       | High                                                             |
| Test Type      | Negative, Functional                                             |
| Test Technique | Decision Table Testing                                           |
| Preconditions  | The user is logged out and valid test credentials are available. |
| Test Data      | Empty username; Empty password; Both fields empty                |

| Step | Action                                               | Expected Result                                      |
| ---- | ---------------------------------------------------- | ---------------------------------------------------- |
| 1    | Open the login page.                                 | The login form is displayed.                         |
| 2    | Enter a valid password and leave the username empty. | The username field remains empty.                    |
| 3    | Attempt authentication.                              | Submission is prevented or rejected.                 |
| 4    | Enter a valid username and leave the password empty. | The password field remains empty.                    |
| 5    | Attempt authentication.                              | Submission is prevented or rejected.                 |
| 6    | Leave both fields empty and attempt authentication.  | Submission is prevented or rejected.                 |
| 7    | Inspect the authentication state.                    | No invalid attempt creates an authenticated session. |

### TC-AUTH-005 — Verify successful logout

| Field          | Details                                 |
| -------------- | --------------------------------------- |
| Test Case ID   | TC-AUTH-005                             |
| Requirement ID | REQ-010                                 |
| Module         | Authentication                          |
| Priority       | High                                    |
| Test Type      | Functional                              |
| Test Technique | State Transition Testing                |
| Preconditions  | A dedicated test user is authenticated. |
| Test Data      | Active authenticated session            |

| Step | Action                                  | Expected Result                              |
| ---- | --------------------------------------- | -------------------------------------------- |
| 1    | Inspect the application navigation.     | The authenticated user state is displayed.   |
| 2    | Select the logout control.              | The logout workflow is initiated.            |
| 3    | Confirm logout if required.             | The authenticated session is terminated.     |
| 4    | Inspect the resulting application page. | The unauthenticated user state is displayed. |
| 5    | Refresh the page.                       | The user remains unauthenticated.            |

### TC-AUTH-006 — Verify protected page access after logout

| Field          | Details                                                                                        |
| -------------- | ---------------------------------------------------------------------------------------------- |
| Test Case ID   | TC-AUTH-006                                                                                    |
| Requirement ID | REQ-010, REQ-022                                                                               |
| Module         | Authentication                                                                                 |
| Priority       | Critical                                                                                       |
| Test Type      | Negative, Security                                                                             |
| Test Technique | State Transition Testing                                                                       |
| Preconditions  | A protected user-specific page has been identified and a dedicated test user is authenticated. |
| Test Data      | Protected account or favorites page URL                                                        |

| Step | Action                                            | Expected Result                                                                             |
| ---- | ------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| 1    | Open the protected page while authenticated.      | The authorized page is accessible.                                                          |
| 2    | Record the protected page URL.                    | The URL is available for subsequent verification.                                           |
| 3    | Log out of the application.                       | The authenticated session is terminated.                                                    |
| 4    | Navigate directly to the recorded protected URL.  | Unauthorized access is prevented.                                                           |
| 5    | Inspect the response.                             | The user is redirected to authentication or receives an appropriate access-denied response. |
| 6    | Inspect the page for private account information. | No protected user-specific information is disclosed.                                        |

## 14. Google Authentication

Requirement: REQ-011

### TC-GOOG-001 — Verify Google authentication initiation

| Field          | Details                                                |
| -------------- | ------------------------------------------------------ |
| Test Case ID   | TC-GOOG-001                                            |
| Requirement ID | REQ-011                                                |
| Module         | Google Authentication                                  |
| Priority       | High                                                   |
| Test Type      | Functional, Integration                                |
| Preconditions  | Google OAuth is configured and the user is logged out. |
| Test Data      | Google authentication control                          |

| Step | Action                                                          | Expected Result                                                        |
| ---- | --------------------------------------------------------------- | ---------------------------------------------------------------------- |
| 1    | Open the application login page.                                | The login page is displayed.                                           |
| 2    | Locate the Google authentication control.                       | The Google sign-in option is available.                                |
| 3    | Select Google authentication.                                   | The Google authentication workflow is initiated.                       |
| 4    | Continue through the application confirmation page if required. | The browser redirects to the legitimate Google authentication service. |
| 5    | Inspect the authentication response.                            | No OAuth configuration error is displayed.                             |

### TC-GOOG-002 — Verify successful Google authentication

| Field          | Details                                                                        |
| -------------- | ------------------------------------------------------------------------------ |
| Test Case ID   | TC-GOOG-002                                                                    |
| Requirement ID | REQ-011                                                                        |
| Module         | Google Authentication                                                          |
| Priority       | High                                                                           |
| Test Type      | Functional, Integration, End-to-End                                            |
| Preconditions  | Google OAuth is configured and an authorized test Google account is available. |
| Test Data      | Dedicated Google test account                                                  |

| Step | Action                                          | Expected Result                                       |
| ---- | ----------------------------------------------- | ----------------------------------------------------- |
| 1    | Open the application login page.                | The Google sign-in option is available.               |
| 2    | Initiate Google authentication.                 | The Google authentication workflow opens.             |
| 3    | Authenticate using the authorized test account. | Google authentication succeeds.                       |
| 4    | Complete the consent process if required.       | The authorized authentication request is processed.   |
| 5    | Return to Pizzashop.                            | The application establishes an authenticated session. |
| 6    | Inspect the application navigation.             | The authenticated user state is displayed.            |
| 7    | Open an authenticated-user feature.             | The authorized feature is accessible.                 |

### TC-GOOG-003 — Verify cancellation of Google authentication

| Field          | Details                                                |
| -------------- | ------------------------------------------------------ |
| Test Case ID   | TC-GOOG-003                                            |
| Requirement ID | REQ-011                                                |
| Module         | Google Authentication                                  |
| Priority       | Medium                                                 |
| Test Type      | Negative, Integration                                  |
| Preconditions  | Google OAuth is configured and the user is logged out. |
| Test Data      | Cancelled authentication request                       |

| Step | Action                                                            | Expected Result                                    |
| ---- | ----------------------------------------------------------------- | -------------------------------------------------- |
| 1    | Initiate Google authentication.                                   | The authentication workflow opens.                 |
| 2    | Cancel or deny authorization using an available provider control. | The authorization request is not completed.        |
| 3    | Return to the application.                                        | The cancelled request is handled gracefully.       |
| 4    | Inspect the authentication state.                                 | The user remains unauthenticated.                  |
| 5    | Inspect available navigation options.                             | The user can return to login or continue browsing. |

### TC-GOOG-004 — Verify repeated Google authentication

| Field          | Details                                                                          |
| -------------- | -------------------------------------------------------------------------------- |
| Test Case ID   | TC-GOOG-004                                                                      |
| Requirement ID | REQ-011, REQ-022                                                                 |
| Module         | Google Authentication                                                            |
| Priority       | High                                                                             |
| Test Type      | Functional, Integration, Data Validation                                         |
| Preconditions  | A dedicated Google account has already been associated with an application user. |
| Test Data      | Previously authenticated Google test account                                     |

| Step | Action                                                               | Expected Result                                 |
| ---- | -------------------------------------------------------------------- | ----------------------------------------------- |
| 1    | Record the existing application user and social account identifiers. | The original account association is documented. |
| 2    | Log out of Pizzashop.                                                | The application session is terminated.          |
| 3    | Authenticate again using the same Google account.                    | Authentication succeeds.                        |
| 4    | Inspect the resulting application user.                              | The original application account is used.       |
| 5    | Verify the corresponding user and social account records.            | No unintended duplicate account is created.     |

## 15. Facebook Authentication

Requirement: REQ-012

### TC-FB-001 — Verify Facebook authentication initiation

| Field          | Details                                                                                       |
| -------------- | --------------------------------------------------------------------------------------------- |
| Test Case ID   | TC-FB-001                                                                                     |
| Requirement ID | REQ-012                                                                                       |
| Module         | Facebook Authentication                                                                       |
| Priority       | High                                                                                          |
| Test Type      | Functional, Integration                                                                       |
| Preconditions  | Facebook OAuth is configured with an authorized callback URL and HTTPS access where required. |
| Test Data      | Facebook authentication control                                                               |

| Step | Action                                                          | Expected Result                                                          |
| ---- | --------------------------------------------------------------- | ------------------------------------------------------------------------ |
| 1    | Open the application login page.                                | The login page is displayed.                                             |
| 2    | Locate the Facebook authentication control.                     | The Facebook sign-in option is available.                                |
| 3    | Select Facebook authentication.                                 | The Facebook authentication workflow is initiated.                       |
| 4    | Continue through the application confirmation page if required. | The browser redirects to the legitimate Facebook authentication service. |
| 5    | Inspect the authentication response.                            | No OAuth configuration error is displayed.                               |

### TC-FB-002 — Verify successful Facebook authentication

| Field          | Details                                                                                                    |
| -------------- | ---------------------------------------------------------------------------------------------------------- |
| Test Case ID   | TC-FB-002                                                                                                  |
| Requirement ID | REQ-012                                                                                                    |
| Module         | Facebook Authentication                                                                                    |
| Priority       | High                                                                                                       |
| Test Type      | Functional, Integration, End-to-End                                                                        |
| Preconditions  | Facebook OAuth is configured and an account authorized for the current Meta application mode is available. |
| Test Data      | Authorized Facebook test account                                                                           |

| Step | Action                                          | Expected Result                                       |
| ---- | ----------------------------------------------- | ----------------------------------------------------- |
| 1    | Open the application login page.                | The Facebook sign-in option is available.             |
| 2    | Initiate Facebook authentication.               | The provider authentication workflow opens.           |
| 3    | Authenticate using the authorized test account. | Facebook authentication succeeds.                     |
| 4    | Grant the required permissions if requested.    | The authorization request is processed.               |
| 5    | Return to Pizzashop.                            | The application establishes an authenticated session. |
| 6    | Inspect the application navigation.             | The authenticated user state is displayed.            |
| 7    | Open an authenticated-user feature.             | The authorized feature is accessible.                 |

### TC-FB-003 — Verify cancellation of Facebook authentication

| Field          | Details                                                  |
| -------------- | -------------------------------------------------------- |
| Test Case ID   | TC-FB-003                                                |
| Requirement ID | REQ-012                                                  |
| Module         | Facebook Authentication                                  |
| Priority       | Medium                                                   |
| Test Type      | Negative, Integration                                    |
| Preconditions  | Facebook OAuth is configured and the user is logged out. |
| Test Data      | Cancelled authentication request                         |

| Step | Action                                                            | Expected Result                                    |
| ---- | ----------------------------------------------------------------- | -------------------------------------------------- |
| 1    | Initiate Facebook authentication.                                 | The authentication workflow opens.                 |
| 2    | Cancel or deny authorization using an available provider control. | The authorization request is not completed.        |
| 3    | Return to the application.                                        | The cancelled request is handled gracefully.       |
| 4    | Inspect the authentication state.                                 | The user remains unauthenticated.                  |
| 5    | Inspect available recovery options.                               | The user can return to login or continue browsing. |

### TC-FB-004 — Verify repeated Facebook authentication

| Field          | Details                                                                              |
| -------------- | ------------------------------------------------------------------------------------ |
| Test Case ID   | TC-FB-004                                                                            |
| Requirement ID | REQ-012, REQ-022                                                                     |
| Module         | Facebook Authentication                                                              |
| Priority       | High                                                                                 |
| Test Type      | Functional, Integration, Data Validation                                             |
| Preconditions  | An authorized Facebook account has already been associated with an application user. |
| Test Data      | Previously authenticated Facebook test account                                       |

| Step | Action                                                               | Expected Result                                 |
| ---- | -------------------------------------------------------------------- | ----------------------------------------------- |
| 1    | Record the existing application user and social account identifiers. | The original account association is documented. |
| 2    | Log out of Pizzashop.                                                | The application session is terminated.          |
| 3    | Authenticate again using the same Facebook account.                  | Authentication succeeds.                        |
| 4    | Inspect the resulting application user.                              | The original application account is used.       |
| 5    | Verify the corresponding user and social account records.            | No unintended duplicate account is created.     |

If the Facebook application configuration or provider authorization prevents execution, document the affected test cases as Blocked with the corresponding reason.

## 16. Password Recovery

Requirement: REQ-013

Local QA adaptation: TC-PWD-001 and TC-PWD-002 use file-based email output instead of an SMTP inbox. This verifies local message generation and the recovery response, not real SMTP delivery. The original formal procedures and preconditions below remain unchanged.

### TC-PWD-001 — Verify password reset request

| Field          | Details                                                                                                 |
| -------------- | ------------------------------------------------------------------------------------------------------- |
| Test Case ID   | TC-PWD-001                                                                                              |
| Requirement ID | REQ-013, REQ-017                                                                                        |
| Module         | Password Recovery                                                                                       |
| Priority       | High                                                                                                    |
| Test Type      | Functional, Integration                                                                                 |
| Preconditions  | SMTP is configured and an active test account with a usable password and controlled email inbox exists. |
| Test Data      | Registered test account email address                                                                   |

| Step | Action                                   | Expected Result                                                         |
| ---- | ---------------------------------------- | ----------------------------------------------------------------------- |
| 1    | Open the login page.                     | The login page is displayed.                                            |
| 2    | Select the password recovery control.    | The password reset request page opens.                                  |
| 3    | Enter the registered test email address. | The email address is accepted.                                          |
| 4    | Submit the password reset request.       | An appropriate confirmation response is displayed.                      |
| 5    | Inspect the controlled test inbox.       | A password reset email is received.                                     |
| 6    | Inspect the email content.               | The message contains the expected password reset instructions and link. |

### TC-PWD-002 — Verify password reset request for an unknown email

| Field          | Details                                                                                         |
| -------------- | ----------------------------------------------------------------------------------------------- |
| Test Case ID   | TC-PWD-002                                                                                      |
| Requirement ID | REQ-013, REQ-022                                                                                |
| Module         | Password Recovery                                                                               |
| Priority       | High                                                                                            |
| Test Type      | Negative, Security                                                                              |
| Test Technique | Equivalence Partitioning                                                                        |
| Preconditions  | The password reset page is accessible and a controlled unregistered email address is available. |
| Test Data      | Unregistered controlled test email address                                                      |

| Step | Action                                                  | Expected Result                                                    |
| ---- | ------------------------------------------------------- | ------------------------------------------------------------------ |
| 1    | Open the password reset request page.                   | The password reset form is displayed.                              |
| 2    | Enter the unregistered email address.                   | The valid-format email address is accepted.                        |
| 3    | Submit the password reset request.                      | A generic confirmation response is displayed.                      |
| 4    | Compare the response with a registered-account request. | The visible response does not disclose whether the account exists. |
| 5    | Inspect the controlled test inbox.                      | No usable password reset link is issued for a nonexistent account. |

### TC-PWD-003 — Verify successful password reset

| Field          | Details                                                                        |
| -------------- | ------------------------------------------------------------------------------ |
| Test Case ID   | TC-PWD-003                                                                     |
| Requirement ID | REQ-013, REQ-010                                                               |
| Module         | Password Recovery                                                              |
| Priority       | High                                                                           |
| Test Type      | Functional, End-to-End                                                         |
| Preconditions  | A dedicated test account and a valid unused password reset link are available. |
| Test Data      | Existing test password; New valid test password                                |

| Step | Action                                                                 | Expected Result                                   |
| ---- | ---------------------------------------------------------------------- | ------------------------------------------------- |
| 1    | Open the valid password reset link.                                    | The password reset form is displayed.             |
| 2    | Enter a new valid password.                                            | The new password is accepted by the field.        |
| 3    | Confirm the new password.                                              | Both password values match.                       |
| 4    | Submit the password reset form.                                        | The password is updated successfully.             |
| 5    | Open the login page and attempt authentication using the old password. | Authentication with the old password is rejected. |
| 6    | Authenticate using the new password.                                   | Authentication succeeds.                          |

### TC-PWD-004 — Verify invalid password reset link handling

| Field          | Details                                                          |
| -------------- | ---------------------------------------------------------------- |
| Test Case ID   | TC-PWD-004                                                       |
| Requirement ID | REQ-013, REQ-022                                                 |
| Module         | Password Recovery                                                |
| Priority       | High                                                             |
| Test Type      | Negative, Security                                               |
| Preconditions  | A password reset link for a dedicated test account is available. |
| Test Data      | Reset URL containing an intentionally invalid token              |

| Step | Action                                                       | Expected Result                                               |
| ---- | ------------------------------------------------------------ | ------------------------------------------------------------- |
| 1    | Obtain a password reset link for the dedicated test account. | A valid reset link is available.                              |
| 2    | Modify the token to create an invalid test URL.              | The modified URL no longer contains the original valid token. |
| 3    | Open the modified URL.                                       | The invalid token is rejected.                                |
| 4    | Inspect the application response.                            | An appropriate invalid-link response is displayed.            |
| 5    | Verify the test account credentials.                         | The existing password remains unchanged.                      |

Perform this test only against the local application and the dedicated test account.

### TC-PWD-005 — Verify password reset link reuse prevention

| Field          | Details                                                                        |
| -------------- | ------------------------------------------------------------------------------ |
| Test Case ID   | TC-PWD-005                                                                     |
| Requirement ID | REQ-013, REQ-022                                                               |
| Module         | Password Recovery                                                              |
| Priority       | High                                                                           |
| Test Type      | Negative, Security                                                             |
| Test Technique | State Transition Testing                                                       |
| Preconditions  | A dedicated test account and a valid unused password reset link are available. |
| Test Data      | One password reset link                                                        |

| Step | Action                                           | Expected Result                                    |
| ---- | ------------------------------------------------ | -------------------------------------------------- |
| 1    | Open the valid password reset link.              | The password reset form is displayed.              |
| 2    | Complete a successful password reset.            | The account password is updated.                   |
| 3    | Reopen the original password reset link.         | The previously used link is rejected.              |
| 4    | Inspect the application response.                | The link cannot authorize another password change. |
| 5    | Verify authentication with the updated password. | The updated password remains valid.                |

### TC-PWD-006 — Verify password mismatch during password reset

| Field          | Details                                          |
| -------------- | ------------------------------------------------ |
| Test Case ID   | TC-PWD-006                                       |
| Requirement ID | REQ-013                                          |
| Module         | Password Recovery                                |
| Priority       | High                                             |
| Test Type      | Negative, Functional                             |
| Preconditions  | A valid unused password reset link is available. |
| Test Data      | Two different valid-format test passwords        |

| Step | Action                                             | Expected Result                                                  |
| ---- | -------------------------------------------------- | ---------------------------------------------------------------- |
| 1    | Open the valid password reset link.                | The password reset form is displayed.                            |
| 2    | Enter a new password.                              | The password is entered.                                         |
| 3    | Enter a different confirmation password.           | The password values do not match.                                |
| 4    | Submit the password reset form.                    | The mismatched passwords are rejected with appropriate feedback. |
| 5    | Verify authentication using the existing password. | The original password remains valid.                             |

## 17. Favorites Management

Requirement: REQ-014

### TC-FAV-001 — Verify adding a product to favorites

| Field          | Details                                                                                |
| -------------- | -------------------------------------------------------------------------------------- |
| Test Case ID   | TC-FAV-001                                                                             |
| Requirement ID | REQ-014                                                                                |
| Module         | Favorites                                                                              |
| Priority       | Medium                                                                                 |
| Test Type      | Functional                                                                             |
| Preconditions  | A dedicated test user is authenticated and the reference product is not already saved. |
| Test Data      | Pizza Margherita                                                                       |

| Step | Action                       | Expected Result                                     |
| ---- | ---------------------------- | --------------------------------------------------- |
| 1    | Open the product catalog.    | The available products are displayed.               |
| 2    | Locate Pizza Margherita.     | The reference product is displayed.                 |
| 3    | Select the favorite control. | The product is marked as a favorite.                |
| 4    | Open the favorites page.     | Pizza Margherita appears in the saved product list. |

### TC-FAV-002 — Verify favorites list display

| Field          | Details                                                     |
| -------------- | ----------------------------------------------------------- |
| Test Case ID   | TC-FAV-002                                                  |
| Requirement ID | REQ-014                                                     |
| Module         | Favorites                                                   |
| Priority       | Medium                                                      |
| Test Type      | Functional, UI                                              |
| Preconditions  | A dedicated test user has exactly two known saved products. |
| Test Data      | Pizza Margherita; Pizza Diavola                             |

| Step | Action                                    | Expected Result                                              |
| ---- | ----------------------------------------- | ------------------------------------------------------------ |
| 1    | Log in using the dedicated test account.  | Authentication succeeds.                                     |
| 2    | Open the favorites page.                  | The favorites page loads successfully.                       |
| 3    | Inspect the saved product list.           | Both expected products are displayed.                        |
| 4    | Inspect the product information.          | The displayed information corresponds to the saved products. |
| 5    | Inspect the list for unexpected products. | No unintended or duplicate products are displayed.           |

### TC-FAV-003 — Verify removing a product from favorites

| Field          | Details                                               |
| -------------- | ----------------------------------------------------- |
| Test Case ID   | TC-FAV-003                                            |
| Requirement ID | REQ-014                                               |
| Module         | Favorites                                             |
| Priority       | Medium                                                |
| Test Type      | Functional                                            |
| Preconditions  | A dedicated test user has at least one saved product. |
| Test Data      | Saved Pizza Margherita                                |

| Step | Action                                         | Expected Result                                       |
| ---- | ---------------------------------------------- | ----------------------------------------------------- |
| 1    | Open the favorites page.                       | The saved product is displayed.                       |
| 2    | Select the available favorite removal control. | The product is removed from the saved list.           |
| 3    | Refresh the favorites page.                    | The removed product does not reappear.                |
| 4    | Open the product catalog.                      | The reference product remains available for purchase. |
| 5    | Inspect the favorite indicator.                | The product is no longer marked as a favorite.        |

### TC-FAV-004 — Verify favorites persistence after reauthentication

| Field          | Details                                               |
| -------------- | ----------------------------------------------------- |
| Test Case ID   | TC-FAV-004                                            |
| Requirement ID | REQ-014                                               |
| Module         | Favorites                                             |
| Priority       | Medium                                                |
| Test Type      | Functional, Regression                                |
| Preconditions  | A dedicated test user has at least one saved product. |
| Test Data      | Existing favorites list                               |

| Step | Action                                             | Expected Result                                        |
| ---- | -------------------------------------------------- | ------------------------------------------------------ |
| 1    | Open the favorites page.                           | The saved products are displayed.                      |
| 2    | Record the saved product list.                     | The original list is available for comparison.         |
| 3    | Log out of the application.                        | The authenticated session is terminated.               |
| 4    | Log in using the same test account.                | Authentication succeeds.                               |
| 5    | Open the favorites page.                           | The original saved product list is restored.           |
| 6    | Compare the saved products with the recorded list. | No unintended loss or duplication of favorites occurs. |

### TC-FAV-005 — Verify unauthenticated favorites access

| Field          | Details                                                                              |
| -------------- | ------------------------------------------------------------------------------------ |
| Test Case ID   | TC-FAV-005                                                                           |
| Requirement ID | REQ-014, REQ-022                                                                     |
| Module         | Favorites                                                                            |
| Priority       | High                                                                                 |
| Test Type      | Negative, Security                                                                   |
| Preconditions  | The authenticated-user favorites URL has been identified and the user is logged out. |
| Test Data      | Protected favorites page URL                                                         |

| Step | Action                                          | Expected Result                                                     |
| ---- | ----------------------------------------------- | ------------------------------------------------------------------- |
| 1    | Open the product catalog as a guest.            | Public product information is accessible.                           |
| 2    | Attempt to use a favorite control if available. | Authentication is requested or the protected action is prevented.   |
| 3    | Navigate directly to the favorites page URL.    | Unauthorized access is prevented.                                   |
| 4    | Inspect the application response.               | No private favorites list is disclosed.                             |
| 5    | Inspect the authentication state.               | The user remains unauthenticated unless a valid login is completed. |

### TC-FAV-006 — Verify favorites isolation between user accounts

| Field          | Details                                                                   |
| -------------- | ------------------------------------------------------------------------- |
| Test Case ID   | TC-FAV-006                                                                |
| Requirement ID | REQ-014, REQ-022                                                          |
| Module         | Favorites                                                                 |
| Priority       | High                                                                      |
| Test Type      | Functional, Security, Data Validation                                     |
| Preconditions  | Two dedicated test accounts with different favorites lists are available. |
| Test Data      | Account A: Pizza Margherita; Account B: Pizza Diavola                     |

| Step | Action                                           | Expected Result                                      |
| ---- | ------------------------------------------------ | ---------------------------------------------------- |
| 1    | Authenticate using Account A.                    | Account A is authenticated.                          |
| 2    | Open the favorites page.                         | Only Account A's configured favorites are displayed. |
| 3    | Log out and authenticate using Account B.        | Account B is authenticated.                          |
| 4    | Open the favorites page.                         | Only Account B's configured favorites are displayed. |
| 5    | Remove Pizza Diavola from Account B's favorites. | Account B's favorites list is updated.               |
| 6    | Log out and authenticate again using Account A.  | Account A is authenticated.                          |
| 7    | Inspect Account A's favorites.                   | Account A's original favorites remain unchanged.     |

## 18. Order Tracking

Requirement: REQ-015

### TC-ORD-001 — Verify order confirmation display

| Field          | Details                                                                        |
| -------------- | ------------------------------------------------------------------------------ |
| Test Case ID   | TC-ORD-001                                                                     |
| Requirement ID | REQ-015, REQ-007                                                               |
| Module         | Order Tracking                                                                 |
| Priority       | Critical                                                                       |
| Test Type      | Functional, End-to-End                                                         |
| Preconditions  | A valid cash on delivery order can be completed in the local test environment. |
| Test Data      | Dedicated test customer; Medium Diavola; Quantity: 1                           |

| Step | Action                                          | Expected Result                                           |
| ---- | ----------------------------------------------- | --------------------------------------------------------- |
| 1    | Prepare a valid shopping cart.                  | The selected product is displayed.                        |
| 2    | Complete checkout using valid test information. | The checkout information is accepted.                     |
| 3    | Submit the cash on delivery order.              | The order is created successfully.                        |
| 4    | Inspect the confirmation page.                  | An order confirmation and reference are displayed.        |
| 5    | Verify the order reference in Django Admin.     | The displayed reference corresponds to the created order. |

### TC-ORD-002 — Verify order details accuracy

| Field          | Details                                                                    |
| -------------- | -------------------------------------------------------------------------- |
| Test Case ID   | TC-ORD-002                                                                 |
| Requirement ID | REQ-015, REQ-006                                                           |
| Module         | Order Tracking                                                             |
| Priority       | High                                                                       |
| Test Type      | Functional, Data Validation                                                |
| Preconditions  | A completed test order with known customer and product information exists. |
| Test Data      | Medium Diavola: 34 RON; Quantity: 1; Fictional delivery information        |

| Step | Action                                             | Expected Result                                            |
| ---- | -------------------------------------------------- | ---------------------------------------------------------- |
| 1    | Open the authorized order tracking page.           | The corresponding order is displayed.                      |
| 2    | Compare the order reference with the stored order. | The references match.                                      |
| 3    | Inspect the product names and quantities.          | The displayed items match the submitted order.             |
| 4    | Inspect the payment method and payable amount.     | The payment information matches the stored order.          |
| 5    | Inspect the delivery information.                  | The displayed information matches the submitted test data. |
| 6    | Compare the displayed details with Django Admin.   | No unintended data discrepancy is identified.              |

### TC-ORD-003 — Verify current order status display

| Field          | Details                                            |
| -------------- | -------------------------------------------------- |
| Test Case ID   | TC-ORD-003                                         |
| Requirement ID | REQ-015, REQ-016                                   |
| Module         | Order Tracking                                     |
| Priority       | High                                               |
| Test Type      | Functional, UI                                     |
| Preconditions  | A dedicated test order with a known status exists. |
| Test Data      | In preparation; On the way; Delivered              |

| Step | Action                                             | Expected Result                                   |
| ---- | -------------------------------------------------- | ------------------------------------------------- |
| 1    | Identify the current order status in Django Admin. | The stored order status is known.                 |
| 2    | Open the authorized order tracking page.           | The tracking page is displayed.                   |
| 3    | Inspect the current status label.                  | The displayed status matches the stored status.   |
| 4    | Inspect the visual progress indicator.             | The indicator represents the correct order stage. |
| 5    | Refresh the tracking page.                         | The current status remains consistent.            |

### TC-ORD-004 — Verify nonexistent order handling

| Field          | Details                                                     |
| -------------- | ----------------------------------------------------------- |
| Test Case ID   | TC-ORD-004                                                  |
| Requirement ID | REQ-015, REQ-022                                            |
| Module         | Order Tracking                                              |
| Priority       | High                                                        |
| Test Type      | Negative, Functional                                        |
| Test Technique | Equivalence Partitioning                                    |
| Preconditions  | The local order tracking URL structure has been identified. |
| Test Data      | Confirmed nonexistent test order reference                  |

| Step | Action                                                                | Expected Result                                                      |
| ---- | --------------------------------------------------------------------- | -------------------------------------------------------------------- |
| 1    | Identify an order reference that does not exist in the test database. | A nonexistent reference is available.                                |
| 2    | Attempt to access the corresponding local tracking URL.               | The request is handled safely.                                       |
| 3    | Inspect the application response.                                     | An appropriate not-found or invalid-reference response is displayed. |
| 4    | Inspect the response for sensitive information.                       | No private order information or internal traceback is disclosed.     |

### TC-ORD-005 — Verify unauthorized access to another customer's order

| Field          | Details                                                                                                                         |
| -------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| Test Case ID   | TC-ORD-005                                                                                                                      |
| Requirement ID | REQ-015, REQ-022                                                                                                                |
| Module         | Order Tracking                                                                                                                  |
| Priority       | Critical                                                                                                                        |
| Test Type      | Negative, Security                                                                                                              |
| Preconditions  | Two dedicated test customers and separate test orders exist. The intended tracking authorization mechanism has been identified. |
| Test Data      | Customer A; Customer B; Separate test order references                                                                          |

| Step | Action                                                                         | Expected Result                                                |
| ---- | ------------------------------------------------------------------------------ | -------------------------------------------------------------- |
| 1    | Create a test order belonging to Customer A.                                   | Customer A's order exists.                                     |
| 2    | Create a separate test order belonging to Customer B.                          | Customer B's order exists.                                     |
| 3    | Open a separate browser session for Customer B.                                | Customer A's authenticated session is not available.           |
| 4    | Attempt to access Customer A's order using only its ordinary order identifier. | Unauthorized access to private order information is prevented. |
| 5    | Inspect the application response.                                              | No protected customer information is disclosed.                |
| 6    | Verify legitimate access using the intended authorization mechanism.           | Authorized order tracking remains functional.                  |

If guest tracking uses a secure bearer link, possession of that valid link must be distinguished from unauthorized access using a predictable order identifier.

Perform this test exclusively against the local application and fictional customer records.

### TC-ORD-006 — Verify unauthenticated access prevention to registered customer orders

| Field          | Details                                                                                                    |
| -------------- | ---------------------------------------------------------------------------------------------------------- |
| Test Case ID   | TC-ORD-006                                                                                                 |
| Requirement ID | REQ-015, REQ-022                                                                                           |
| Module         | Order Tracking                                                                                             |
| Priority       | Critical                                                                                                   |
| Test Type      | Negative, Security, Regression                                                                             |
| Test Technique | Equivalence Partitioning                                                                                   |
| Preconditions  | A registered customer has an existing test order. A separate unauthenticated browser session is available. |
| Test Data      | Registered customer order reference; Unauthenticated browser session                                       |

| Step | Action                                                              | Expected Result                                        |
| ---- | ------------------------------------------------------------------- | ------------------------------------------------------ |
| 1    | Identify an existing order belonging to a registered test customer. | The order reference is available.                      |
| 2    | Open a separate browser session without authentication.             | No authenticated customer session is available.        |
| 3    | Navigate directly to the registered customer's order tracking URL.  | The application returns HTTP 404.                      |
| 4    | Inspect the application response.                                   | No private customer or order information is disclosed. |

### TC-ORD-007 — Verify authorized guest order access

| Field          | Details                                                                            |
| -------------- | ---------------------------------------------------------------------------------- |
| Test Case ID   | TC-ORD-007                                                                         |
| Requirement ID | REQ-015, REQ-022                                                                   |
| Module         | Order Tracking                                                                     |
| Priority       | High                                                                               |
| Test Type      | Functional, Integration, Regression                                                |
| Preconditions  | Guest checkout is available and the browser has no authenticated customer session. |
| Test Data      | Valid product; Fictional customer information; Cash on delivery                    |

| Step | Action                                                                       | Expected Result                                                                       |
| ---- | ---------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- |
| 1    | Open a new unauthenticated browser session.                                  | Guest access to the application is available.                                         |
| 2    | Add a valid product to the shopping cart.                                    | The selected product is added successfully.                                           |
| 3    | Complete checkout using fictional customer information and cash on delivery. | The guest order is created successfully.                                              |
| 4    | Inspect the resulting order confirmation page.                               | The authorized guest can access the order details with HTTP 200.                      |
| 5    | Record the order reference.                                                  | The guest order can be identified for subsequent verification.                        |
| 6    | Refresh the order tracking page within the same browser session.             | Authorized access remains available and the order information is displayed correctly. |

Guest order authorization depends on the originating browser session remaining available.

### TC-ORD-008 — Verify unauthorized guest order access prevention

| Field          | Details                                                                      |
| -------------- | ---------------------------------------------------------------------------- |
| Test Case ID   | TC-ORD-008                                                                   |
| Requirement ID | REQ-015, REQ-022                                                             |
| Module         | Order Tracking                                                               |
| Priority       | Critical                                                                     |
| Test Type      | Negative, Security, Regression                                               |
| Test Technique | Equivalence Partitioning                                                     |
| Preconditions  | A guest order exists and is associated with its originating browser session. |
| Test Data      | Existing guest order reference; Independent unauthenticated browser session  |

| Step | Action                                                                    | Expected Result                                                 |
| ---- | ------------------------------------------------------------------------- | --------------------------------------------------------------- |
| 1    | Identify a guest order created in an authorized browser session.          | The guest order reference is available.                         |
| 2    | Verify access using the originating browser session.                      | The authorized guest can access the order details.              |
| 3    | Open an independent browser session without the original session cookies. | The new session does not possess the guest order authorization. |
| 4    | Navigate directly to the existing guest order tracking URL.               | The application returns HTTP 404.                               |
| 5    | Inspect the application response.                                         | No private customer or order information is disclosed.          |

Separate incognito windows may share the same browser session. Ensure that the negative test uses an independent session without the original authorization cookies.

## 19. Order Status Management

Requirement: REQ-016

### TC-STS-001 — Verify initial order status

| Field          | Details                                                  |
| -------------- | -------------------------------------------------------- |
| Test Case ID   | TC-STS-001                                               |
| Requirement ID | REQ-016                                                  |
| Module         | Order Status Management                                  |
| Priority       | High                                                     |
| Test Type      | Functional                                               |
| Test Technique | State Transition Testing                                 |
| Preconditions  | The configured initial order status has been identified. |
| Test Data      | Newly created cash on delivery test order                |

| Step | Action                             | Expected Result                                       |
| ---- | ---------------------------------- | ----------------------------------------------------- |
| 1    | Complete a valid test order.       | The order is created successfully.                    |
| 2    | Open the order in Django Admin.    | The stored order is displayed.                        |
| 3    | Inspect the initial status.        | The status matches the configured initial state.      |
| 4    | Open the authorized tracking page. | The same initial status is displayed to the customer. |

### TC-STS-002 — Verify transition to on-the-way status

| Field          | Details                                                                |
| -------------- | ---------------------------------------------------------------------- |
| Test Case ID   | TC-STS-002                                                             |
| Requirement ID | REQ-016, REQ-015                                                       |
| Module         | Order Status Management                                                |
| Priority       | High                                                                   |
| Test Type      | Functional, Integration                                                |
| Test Technique | State Transition Testing                                               |
| Preconditions  | An authorized administrator and an order in preparation are available. |
| Test Data      | In preparation to On the way                                           |

| Step | Action                              | Expected Result                                   |
| ---- | ----------------------------------- | ------------------------------------------------- |
| 1    | Authenticate in Django Admin.       | Administrative access is available.               |
| 2    | Open the dedicated test order.      | The order is in preparation.                      |
| 3    | Change the status to On the way.    | The new status can be selected.                   |
| 4    | Save the order.                     | The status update is stored successfully.         |
| 5    | Refresh the customer tracking page. | The new status is displayed.                      |
| 6    | Inspect the progress indicator.     | The indicator represents the updated order stage. |

### TC-STS-003 — Verify transition to delivered status

| Field          | Details                                                                        |
| -------------- | ------------------------------------------------------------------------------ |
| Test Case ID   | TC-STS-003                                                                     |
| Requirement ID | REQ-016, REQ-015                                                               |
| Module         | Order Status Management                                                        |
| Priority       | High                                                                           |
| Test Type      | Functional, Integration                                                        |
| Test Technique | State Transition Testing                                                       |
| Preconditions  | An authorized administrator and an order with On the way status are available. |
| Test Data      | On the way to Delivered                                                        |

| Step | Action                                         | Expected Result                                        |
| ---- | ---------------------------------------------- | ------------------------------------------------------ |
| 1    | Open the dedicated test order in Django Admin. | The current status is On the way.                      |
| 2    | Change the status to Delivered.                | The new status can be selected.                        |
| 3    | Save the order.                                | The delivered status is stored successfully.           |
| 4    | Refresh the customer tracking page.            | The delivered status is displayed.                     |
| 5    | Inspect the visual progress indicator.         | The completed delivery stage is represented correctly. |

### TC-STS-004 — Verify order status persistence

| Field          | Details                                               |
| -------------- | ----------------------------------------------------- |
| Test Case ID   | TC-STS-004                                            |
| Requirement ID | REQ-016                                               |
| Module         | Order Status Management                               |
| Priority       | High                                                  |
| Test Type      | Functional, Regression                                |
| Preconditions  | A dedicated test order has a recently updated status. |
| Test Data      | Stored updated order status                           |

| Step | Action                                          | Expected Result                                |
| ---- | ----------------------------------------------- | ---------------------------------------------- |
| 1    | Record the updated order status.                | The expected status is documented.             |
| 2    | Close and reopen the administrative order page. | The updated status remains stored.             |
| 3    | Refresh the customer tracking page.             | The updated status remains visible.            |
| 4    | Restart the local Django development server.    | The application restarts successfully.         |
| 5    | Reopen the administrative and tracking pages.   | The updated status persists after the restart. |

### TC-STS-005 — Verify unauthorized order status modification prevention

| Field          | Details                                                                                          |
| -------------- | ------------------------------------------------------------------------------------------------ |
| Test Case ID   | TC-STS-005                                                                                       |
| Requirement ID | REQ-016, REQ-022                                                                                 |
| Module         | Order Status Management                                                                          |
| Priority       | Critical                                                                                         |
| Test Type      | Negative, Security                                                                               |
| Preconditions  | A regular test user without administrative permissions and a dedicated test order are available. |
| Test Data      | Non-administrative account; Known order status                                                   |

| Step | Action                                                            | Expected Result                                              |
| ---- | ----------------------------------------------------------------- | ------------------------------------------------------------ |
| 1    | Record the current test order status.                             | The original status is documented.                           |
| 2    | Authenticate using the regular test account.                      | The user is authenticated without administrative privileges. |
| 3    | Attempt to access the administrative order modification page.     | Unauthorized administrative access is denied.                |
| 4    | Inspect the customer-facing order tracking page.                  | No unauthorized status modification control is available.    |
| 5    | Verify the stored order status using an authorized administrator. | The original status remains unchanged.                       |

This test covers the identified administrative access path. Any additional status-changing endpoints require separate authorization testing.

## 20. Email Notifications

Requirement: REQ-017

### TC-EMAIL-001 — Verify email notification after order status change

| Field          | Details                                                                                          |
| -------------- | ------------------------------------------------------------------------------------------------ |
| Test Case ID   | TC-EMAIL-001                                                                                     |
| Requirement ID | REQ-017, REQ-016                                                                                 |
| Module         | Email Notifications                                                                              |
| Priority       | High                                                                                             |
| Test Type      | Functional, Integration                                                                          |
| Preconditions  | SMTP is configured, the notification trigger is known, and a controlled test inbox is available. |
| Test Data      | Dedicated test order; Supported status transition                                                |

| Step | Action                                                                | Expected Result                                               |
| ---- | --------------------------------------------------------------------- | ------------------------------------------------------------- |
| 1    | Create or identify a test order associated with the controlled inbox. | The test order is available.                                  |
| 2    | Record the current inbox state.                                       | Existing messages are distinguishable from new notifications. |
| 3    | Change the order status using Django Admin.                           | The supported status transition is saved.                     |
| 4    | Inspect the controlled inbox within the expected delivery window.     | The corresponding notification email is received.             |
| 5    | Compare the notification with the updated order.                      | The message corresponds to the correct order and status.      |

### TC-EMAIL-002 — Verify notification recipient accuracy

| Field          | Details                                                                           |
| -------------- | --------------------------------------------------------------------------------- |
| Test Case ID   | TC-EMAIL-002                                                                      |
| Requirement ID | REQ-017, REQ-022                                                                  |
| Module         | Email Notifications                                                               |
| Priority       | High                                                                              |
| Test Type      | Functional, Security, Data Validation                                             |
| Preconditions  | Two dedicated test orders with separate controlled email addresses are available. |
| Test Data      | Customer A inbox; Customer B inbox                                                |

| Step | Action                                                              | Expected Result                                                        |
| ---- | ------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| 1    | Associate Customer A's test order with the first controlled inbox.  | The recipient information is stored correctly.                         |
| 2    | Associate Customer B's test order with the second controlled inbox. | The second recipient is stored correctly.                              |
| 3    | Trigger a notification for Customer A's order.                      | The notification workflow is initiated.                                |
| 4    | Inspect Customer A's inbox.                                         | The corresponding notification is received.                            |
| 5    | Inspect Customer B's inbox.                                         | Customer A's private order notification is not received by Customer B. |

### TC-EMAIL-003 — Verify order notification content

| Field          | Details                                                            |
| -------------- | ------------------------------------------------------------------ |
| Test Case ID   | TC-EMAIL-003                                                       |
| Requirement ID | REQ-017                                                            |
| Module         | Email Notifications                                                |
| Priority       | Medium                                                             |
| Test Type      | Functional, Usability                                              |
| Preconditions  | A notification email for a dedicated test order has been received. |
| Test Data      | Order status notification email                                    |

| Step | Action                                                             | Expected Result                                                              |
| ---- | ------------------------------------------------------------------ | ---------------------------------------------------------------------------- |
| 1    | Open the received notification email.                              | The message is readable.                                                     |
| 2    | Inspect the subject and sender information.                        | The message can be identified as a Pizzashop notification.                   |
| 3    | Inspect the order reference and status information where included. | The information matches the corresponding order.                             |
| 4    | Inspect the message formatting.                                    | No unintended placeholders or broken formatting are displayed.               |
| 5    | Inspect any included tracking link.                                | The link points to the intended application destination.                     |
| 6    | Inspect the message for sensitive technical information.           | No application credentials or internal diagnostic information are disclosed. |

### TC-EMAIL-004 — Verify SMTP failure handling

| Field          | Details                                                                            |
| -------------- | ---------------------------------------------------------------------------------- |
| Test Case ID   | TC-EMAIL-004                                                                       |
| Requirement ID | REQ-017                                                                            |
| Module         | Email Notifications                                                                |
| Priority       | High                                                                               |
| Test Type      | Negative, Integration, Reliability                                                 |
| Preconditions  | An isolated test environment with a simulated email delivery failure is available. |
| Test Data      | Simulated SMTP connection or delivery error                                        |

| Step | Action                                                                        | Expected Result                                                                          |
| ---- | ----------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| 1    | Prepare an isolated test configuration that simulates email delivery failure. | The failure condition is available without changing production credentials.              |
| 2    | Create or identify a dedicated test order.                                    | The order is available for testing.                                                      |
| 3    | Trigger a supported order status notification.                                | The email delivery failure is encountered.                                               |
| 4    | Inspect the application response.                                             | The failure is handled without exposing sensitive information or an unhandled traceback. |
| 5    | Inspect the stored order state.                                               | Order data remains consistent with the defined failure-handling policy.                  |
| 6    | Restore the normal test email configuration.                                  | Normal notification functionality can be verified again.                                 |

The expected transaction and retry behavior must be confirmed before execution. Use an isolated test configuration or mocked email backend rather than modifying working SMTP credentials.

### TC-EMAIL-005 — Verify duplicate notification prevention

| Field          | Details                                                                                                |
| -------------- | ------------------------------------------------------------------------------------------------------ |
| Test Case ID   | TC-EMAIL-005                                                                                           |
| Requirement ID | REQ-017, REQ-016                                                                                       |
| Module         | Email Notifications                                                                                    |
| Priority       | Medium                                                                                                 |
| Test Type      | Functional, Regression                                                                                 |
| Preconditions  | Notifications are configured to trigger on supported status changes rather than unchanged order saves. |
| Test Data      | One dedicated test order and one status transition                                                     |

| Step | Action                                                 | Expected Result                                                 |
| ---- | ------------------------------------------------------ | --------------------------------------------------------------- |
| 1    | Record the initial test inbox state.                   | A notification baseline is available.                           |
| 2    | Change the test order status once.                     | The corresponding notification is triggered.                    |
| 3    | Verify receipt of the notification.                    | One expected notification is received.                          |
| 4    | Reopen and save the order without changing its status. | The existing order status remains unchanged.                    |
| 5    | Inspect the controlled inbox again.                    | No unintended duplicate status-change notification is received. |

## 21. Abandoned Cart Reminders

Requirement: REQ-018

### TC-ACR-001 — Verify abandoned cart eligibility

| Field          | Details                                                                                                  |
| -------------- | -------------------------------------------------------------------------------------------------------- |
| Test Case ID   | TC-ACR-001                                                                                               |
| Requirement ID | REQ-018                                                                                                  |
| Module         | Abandoned Cart Reminders                                                                                 |
| Priority       | High                                                                                                     |
| Test Type      | Functional                                                                                               |
| Test Technique | Boundary Value Analysis                                                                                  |
| Preconditions  | The abandonment threshold, recipient eligibility, and reminder execution mechanism have been identified. |
| Test Data      | Eligible nonempty carts immediately before, at, and after the configured threshold                       |

| Step | Action                                                  | Expected Result                                                          |
| ---- | ------------------------------------------------------- | ------------------------------------------------------------------------ |
| 1    | Identify the configured abandonment threshold.          | The applicable time boundary is documented.                              |
| 2    | Prepare eligible test carts with controlled timestamps. | Carts representing the selected boundary conditions are available.       |
| 3    | Execute the reminder eligibility evaluation.            | Each cart is evaluated against the configured rules.                     |
| 4    | Inspect the cart immediately before the threshold.      | The cart is not prematurely eligible.                                    |
| 5    | Inspect the cart exactly at the threshold.              | Eligibility matches the documented inclusive or exclusive boundary rule. |
| 6    | Inspect the cart after the threshold.                   | The cart is eligible when all remaining conditions are satisfied.        |

Use controlled test timestamps rather than changing the system clock.

### TC-ACR-002 — Verify abandoned cart reminder delivery

| Field          | Details                                                                                             |
| -------------- | --------------------------------------------------------------------------------------------------- |
| Test Case ID   | TC-ACR-002                                                                                          |
| Requirement ID | REQ-018, REQ-017                                                                                    |
| Module         | Abandoned Cart Reminders                                                                            |
| Priority       | High                                                                                                |
| Test Type      | Functional, Integration                                                                             |
| Preconditions  | An eligible abandoned test cart, configured reminder mechanism, and controlled inbox are available. |
| Test Data      | Nonempty abandoned cart associated with a dedicated test customer                                   |

| Step | Action                                                    | Expected Result                                            |
| ---- | --------------------------------------------------------- | ---------------------------------------------------------- |
| 1    | Prepare an eligible abandoned test cart.                  | All reminder eligibility conditions are satisfied.         |
| 2    | Record the current test inbox state.                      | Existing messages are distinguishable from new reminders.  |
| 3    | Execute the configured reminder mechanism.                | The eligible cart is processed.                            |
| 4    | Inspect the controlled inbox.                             | The expected abandoned cart reminder is received.          |
| 5    | Inspect the reminder content.                             | The message corresponds to the intended customer and cart. |
| 6    | Inspect the reminder tracking information if implemented. | The successful reminder event is recorded correctly.       |

### TC-ACR-003 — Verify completed order exclusion

| Field          | Details                                                                     |
| -------------- | --------------------------------------------------------------------------- |
| Test Case ID   | TC-ACR-003                                                                  |
| Requirement ID | REQ-018, REQ-007                                                            |
| Module         | Abandoned Cart Reminders                                                    |
| Priority       | High                                                                        |
| Test Type      | Negative, Integration                                                       |
| Preconditions  | A dedicated test customer and a successfully completed order are available. |
| Test Data      | Cart associated with a completed order                                      |

| Step | Action                                                        | Expected Result                                                |
| ---- | ------------------------------------------------------------- | -------------------------------------------------------------- |
| 1    | Prepare a shopping cart using the dedicated test account.     | The cart contains valid products.                              |
| 2    | Complete a successful test order.                             | The order is created and the purchased cart items are cleared. |
| 3    | Evaluate reminder eligibility after the applicable threshold. | The completed purchase is not treated as an abandoned cart.    |
| 4    | Execute the configured reminder mechanism.                    | No reminder is generated for the completed purchase.           |
| 5    | Inspect the controlled inbox.                                 | No unintended abandoned cart reminder is received.             |

### TC-ACR-004 — Verify duplicate reminder prevention

| Field          | Details                                                                        |
| -------------- | ------------------------------------------------------------------------------ |
| Test Case ID   | TC-ACR-004                                                                     |
| Requirement ID | REQ-018                                                                        |
| Module         | Abandoned Cart Reminders                                                       |
| Priority       | Medium                                                                         |
| Test Type      | Functional, Regression                                                         |
| Preconditions  | The reminder frequency policy is known and an eligible test cart is available. |
| Test Data      | One abandoned cart processed repeatedly within the same reminder interval      |

| Step | Action                                                                  | Expected Result                                                               |
| ---- | ----------------------------------------------------------------------- | ----------------------------------------------------------------------------- |
| 1    | Execute the reminder mechanism for the eligible test cart.              | The expected reminder is generated.                                           |
| 2    | Verify receipt in the controlled inbox.                                 | The initial reminder is received.                                             |
| 3    | Execute the reminder mechanism again within the same reminder interval. | The previously processed cart is evaluated according to the frequency policy. |
| 4    | Inspect the controlled inbox.                                           | No unintended duplicate reminder is received.                                 |
| 5    | Inspect reminder tracking information if available.                     | The recorded reminder state remains consistent.                               |

### TC-ACR-005 — Verify empty cart exclusion

| Field          | Details                                                    |
| -------------- | ---------------------------------------------------------- |
| Test Case ID   | TC-ACR-005                                                 |
| Requirement ID | REQ-018                                                    |
| Module         | Abandoned Cart Reminders                                   |
| Priority       | Medium                                                     |
| Test Type      | Negative, Functional                                       |
| Test Technique | Equivalence Partitioning                                   |
| Preconditions  | A dedicated test customer with an empty cart is available. |
| Test Data      | Empty cart older than the configured abandonment threshold |

| Step | Action                                                        | Expected Result                                |
| ---- | ------------------------------------------------------------- | ---------------------------------------------- |
| 1    | Prepare an empty test cart or equivalent empty-cart state.    | No purchasable items are present.              |
| 2    | Evaluate the cart after the configured abandonment threshold. | The empty cart is not eligible for a reminder. |
| 3    | Execute the configured reminder mechanism.                    | No reminder is generated for the empty cart.   |
| 4    | Inspect the controlled inbox.                                 | No unintended reminder is received.            |

## 22. Contact Form

Requirement: REQ-019

### TC-CON-001 — Verify successful contact form submission

| Field          | Details                                                                                    |
| -------------- | ------------------------------------------------------------------------------------------ |
| Test Case ID   | TC-CON-001                                                                                 |
| Requirement ID | REQ-019                                                                                    |
| Module         | Contact Form                                                                               |
| Priority       | High                                                                                       |
| Test Type      | Functional, Integration                                                                    |
| Preconditions  | The contact form is accessible and the configured email delivery mechanism is operational. |
| Test Data      | Fictional customer name; Controlled test email; QA contact message                         |

| Step | Action                                                       | Expected Result                                      |
| ---- | ------------------------------------------------------------ | ---------------------------------------------------- |
| 1    | Open the contact page.                                       | The contact form is displayed.                       |
| 2    | Complete all required fields with valid test information.    | The information is accepted.                         |
| 3    | Enter a recognizable QA test message.                        | The message is accepted.                             |
| 4    | Submit the contact form.                                     | The submission is processed successfully.            |
| 5    | Inspect the configured recipient inbox.                      | The corresponding contact message is received.       |
| 6    | Compare the received message with the submitted information. | The message content matches the submitted test data. |

### TC-CON-002 — Verify mandatory contact form fields

| Field          | Details                                                 |
| -------------- | ------------------------------------------------------- |
| Test Case ID   | TC-CON-002                                              |
| Requirement ID | REQ-019                                                 |
| Module         | Contact Form                                            |
| Priority       | High                                                    |
| Test Type      | Negative, Functional                                    |
| Test Technique | Equivalence Partitioning                                |
| Preconditions  | The mandatory contact form fields have been identified. |
| Test Data      | Empty mandatory field                                   |

| Step | Action                                                   | Expected Result                                      |
| ---- | -------------------------------------------------------- | ---------------------------------------------------- |
| 1    | Open the contact page.                                   | The contact form is displayed.                       |
| 2    | Complete all mandatory fields except one.                | The selected mandatory field remains empty.          |
| 3    | Attempt to submit the form.                              | Submission is prevented or rejected.                 |
| 4    | Inspect the validation feedback.                         | The missing information is identified appropriately. |
| 5    | Inspect the controlled recipient inbox.                  | No invalid contact message is delivered.             |
| 6    | Repeat independently for each remaining mandatory field. | All mandatory fields are validated correctly.        |

### TC-CON-003 — Verify invalid contact email validation

| Field          | Details                                   |
| -------------- | ----------------------------------------- |
| Test Case ID   | TC-CON-003                                |
| Requirement ID | REQ-019                                   |
| Module         | Contact Form                              |
| Priority       | High                                      |
| Test Type      | Negative, Functional                      |
| Test Technique | Equivalence Partitioning                  |
| Preconditions  | The contact form contains an email field. |
| Test Data      | qa.customer; qa@; @example.com            |

| Step | Action                                                        | Expected Result                                             |
| ---- | ------------------------------------------------------------- | ----------------------------------------------------------- |
| 1    | Open the contact page.                                        | The contact form is displayed.                              |
| 2    | Complete the remaining fields with valid test information.    | The information is accepted.                                |
| 3    | Enter an invalid email address.                               | The invalid value is entered or prevented by the interface. |
| 4    | Attempt to submit the form.                                   | The invalid email is rejected or submission is prevented.   |
| 5    | Inspect the configured recipient inbox.                       | No invalid contact message is delivered.                    |
| 6    | Repeat independently for the remaining invalid email formats. | Each invalid format is handled appropriately.               |

### TC-CON-004 — Verify contact submission feedback

| Field          | Details                                                      |
| -------------- | ------------------------------------------------------------ |
| Test Case ID   | TC-CON-004                                                   |
| Requirement ID | REQ-019                                                      |
| Module         | Contact Form                                                 |
| Priority       | Medium                                                       |
| Test Type      | Functional, Usability                                        |
| Preconditions  | The contact form and its delivery mechanism are operational. |
| Test Data      | Valid fictional contact information                          |

| Step | Action                                                 | Expected Result                                                |
| ---- | ------------------------------------------------------ | -------------------------------------------------------------- |
| 1    | Complete the contact form with valid test information. | The form is ready for submission.                              |
| 2    | Submit the contact form once.                          | The request is processed.                                      |
| 3    | Inspect the resulting application page.                | Clear submission feedback is displayed.                        |
| 4    | Verify the actual delivery outcome.                    | The displayed feedback is consistent with the delivery result. |
| 5    | Inspect the available navigation options.              | The user can continue using the application.                   |

## 23. Administration Dashboard

Requirement: REQ-020

### TC-ADM-001 — Verify successful administrator authentication

| Field          | Details                                                |
| -------------- | ------------------------------------------------------ |
| Test Case ID   | TC-ADM-001                                             |
| Requirement ID | REQ-020                                                |
| Module         | Administration Dashboard                               |
| Priority       | Critical                                               |
| Test Type      | Functional, Smoke                                      |
| Preconditions  | An authorized local test administrator account exists. |
| Test Data      | Valid administrator credentials                        |

| Step | Action                                     | Expected Result                                      |
| ---- | ------------------------------------------ | ---------------------------------------------------- |
| 1    | Open the Django administration login page. | The administrative login form is displayed.          |
| 2    | Enter valid administrator credentials.     | The credentials are accepted.                        |
| 3    | Submit the login form.                     | Administrator authentication succeeds.               |
| 4    | Inspect the administration dashboard.      | Authorized management modules are displayed.         |
| 5    | Open the product management module.        | The authorized administrative feature is accessible. |

### TC-ADM-002 — Verify product creation

| Field          | Details                                                                               |
| -------------- | ------------------------------------------------------------------------------------- |
| Test Case ID   | TC-ADM-002                                                                            |
| Requirement ID | REQ-020, REQ-002                                                                      |
| Module         | Administration Dashboard                                                              |
| Priority       | High                                                                                  |
| Test Type      | Functional, CRUD                                                                      |
| Preconditions  | An authorized administrator is authenticated and valid product reference data exists. |
| Test Data      | QA Test Pizza; Valid category; Valid price; Non-sensitive test image                  |

| Step | Action                                                       | Expected Result                                                          |
| ---- | ------------------------------------------------------------ | ------------------------------------------------------------------------ |
| 1    | Open product management in Django Admin.                     | The product management interface is displayed.                           |
| 2    | Select the product creation control.                         | The product creation form opens.                                         |
| 3    | Complete all required product fields.                        | Valid product information is accepted.                                   |
| 4    | Configure the required availability and pricing information. | The test product is configured for display.                              |
| 5    | Save the product.                                            | The new product is stored successfully.                                  |
| 6    | Open the public product catalog.                             | The available test product is displayed with the configured information. |

### TC-ADM-003 — Verify product modification

| Field          | Details                                                         |
| -------------- | --------------------------------------------------------------- |
| Test Case ID   | TC-ADM-003                                                      |
| Requirement ID | REQ-020, REQ-002                                                |
| Module         | Administration Dashboard                                        |
| Priority       | High                                                            |
| Test Type      | Functional, CRUD                                                |
| Preconditions  | An authorized administrator and a dedicated test product exist. |
| Test Data      | QA Test Pizza; Updated description and applicable price         |

| Step | Action                                           | Expected Result                                         |
| ---- | ------------------------------------------------ | ------------------------------------------------------- |
| 1    | Open the dedicated test product in Django Admin. | The existing product information is displayed.          |
| 2    | Record the original product information.         | The original values are available for comparison.       |
| 3    | Modify the description and applicable price.     | The new values are accepted.                            |
| 4    | Save the product.                                | The modifications are stored successfully.              |
| 5    | Reopen the product record.                       | The updated values persist.                             |
| 6    | Inspect the corresponding public product page.   | The updated product information is displayed correctly. |

### TC-ADM-004 — Verify test product deletion

| Field          | Details                                                                                              |
| -------------- | ---------------------------------------------------------------------------------------------------- |
| Test Case ID   | TC-ADM-004                                                                                           |
| Requirement ID | REQ-020, REQ-002                                                                                     |
| Module         | Administration Dashboard                                                                             |
| Priority       | High                                                                                                 |
| Test Type      | Functional, CRUD                                                                                     |
| Preconditions  | An authorized administrator and a disposable test product without required order dependencies exist. |
| Test Data      | Dedicated QA Test Pizza                                                                              |

| Step | Action                                             | Expected Result                                          |
| ---- | -------------------------------------------------- | -------------------------------------------------------- |
| 1    | Locate the dedicated test product in Django Admin. | The correct test product is identified.                  |
| 2    | Select the delete control.                         | The deletion confirmation page is displayed.             |
| 3    | Review the affected objects.                       | No unrelated or required business records are affected.  |
| 4    | Confirm deletion of the dedicated test product.    | The test product is deleted successfully.                |
| 5    | Inspect the administrative product list.           | The deleted product is no longer listed.                 |
| 6    | Inspect the public product catalog.                | The deleted product is no longer available for purchase. |

Never delete existing business products or historical order records during this test.

### TC-ADM-005 — Verify discount code administration

| Field          | Details                                                                            |
| -------------- | ---------------------------------------------------------------------------------- |
| Test Case ID   | TC-ADM-005                                                                         |
| Requirement ID | REQ-020, REQ-005                                                                   |
| Module         | Administration Dashboard                                                           |
| Priority       | High                                                                               |
| Test Type      | Functional, Integration, CRUD                                                      |
| Preconditions  | An authorized administrator and an eligible test shopping cart are available.      |
| Test Data      | Unique QA discount code; Supported discount value; Valid eligibility configuration |

| Step | Action                                                         | Expected Result                                             |
| ---- | -------------------------------------------------------------- | ----------------------------------------------------------- |
| 1    | Open discount code management in Django Admin.                 | The discount management interface is displayed.             |
| 2    | Create a unique test discount code.                            | Valid discount configuration is accepted.                   |
| 3    | Save the discount code.                                        | The discount code is stored successfully.                   |
| 4    | Apply the code to an eligible test shopping cart.              | The configured discount is applied correctly.               |
| 5    | Disable the code using the supported administrative mechanism. | The code becomes unavailable for new eligible applications. |
| 6    | Attempt to apply the disabled code to a fresh test cart.       | The disabled code is rejected.                              |

Confirm the supported discount types and activation controls before execution.

### TC-ADM-006 — Verify administrative access restrictions

| Field          | Details                                                           |
| -------------- | ----------------------------------------------------------------- |
| Test Case ID   | TC-ADM-006                                                        |
| Requirement ID | REQ-020, REQ-022                                                  |
| Module         | Administration Dashboard                                          |
| Priority       | Critical                                                          |
| Test Type      | Negative, Security                                                |
| Preconditions  | A regular test account without administrative permissions exists. |
| Test Data      | Guest session; Regular authenticated user                         |

| Step | Action                                                                 | Expected Result                                       |
| ---- | ---------------------------------------------------------------------- | ----------------------------------------------------- |
| 1    | Open the administration URL as an unauthenticated visitor.             | Administrative content is not accessible.             |
| 2    | Authenticate using the regular test account.                           | Normal customer authentication succeeds.              |
| 3    | Attempt to access the administration dashboard.                        | Administrative access is denied.                      |
| 4    | Attempt to access an identified administrative product management URL. | Unauthorized management access is prevented.          |
| 5    | Inspect the response.                                                  | No protected administrative information is disclosed. |
| 6    | Verify that no administrative data has changed.                        | Existing administrative records remain unchanged.     |

## 24. Responsive Design and Usability

Requirement: REQ-021

### TC-UI-001 — Verify desktop layout

| Field          | Details                                                                  |
| -------------- | ------------------------------------------------------------------------ |
| Test Case ID   | TC-UI-001                                                                |
| Requirement ID | REQ-021                                                                  |
| Module         | Responsive Design and Usability                                          |
| Priority       | Medium                                                                   |
| Test Type      | UI, Compatibility                                                        |
| Preconditions  | The local application is operational and a desktop browser is available. |
| Test Data      | Desktop viewport: 1920 x 1080 CSS pixels; Browser zoom: 100%             |

| Step | Action                                                | Expected Result                                           |
| ---- | ----------------------------------------------------- | --------------------------------------------------------- |
| 1    | Configure the specified desktop viewport.             | The intended viewport dimensions are active.              |
| 2    | Open the homepage.                                    | The main content is displayed correctly.                  |
| 3    | Inspect the navigation and promotional content.       | Important elements are visible and usable.                |
| 4    | Open the product catalog and product details.         | Product information and controls are displayed correctly. |
| 5    | Inspect the shopping cart and checkout pages.         | Essential controls remain visible and usable.             |
| 6    | Inspect the pages for unintended horizontal overflow. | No unnecessary page-level horizontal scrolling occurs.    |

### TC-UI-002 — Verify tablet layout

| Field          | Details                                           |
| -------------- | ------------------------------------------------- |
| Test Case ID   | TC-UI-002                                         |
| Requirement ID | REQ-021                                           |
| Module         | Responsive Design and Usability                   |
| Priority       | Medium                                            |
| Test Type      | UI, Compatibility                                 |
| Preconditions  | Browser responsive device emulation is available. |
| Test Data      | Tablet viewport: 768 x 1024 CSS pixels            |

| Step | Action                                                             | Expected Result                                       |
| ---- | ------------------------------------------------------------------ | ----------------------------------------------------- |
| 1    | Configure the tablet viewport.                                     | The intended viewport dimensions are active.          |
| 2    | Open the homepage and product catalog.                             | The layout adapts to the available width.             |
| 3    | Inspect product cards and navigation controls.                     | Important content remains visible and usable.         |
| 4    | Open a product details page.                                       | Product customization controls remain accessible.     |
| 5    | Inspect the shopping cart and checkout pages.                      | Essential content fits within the available viewport. |
| 6    | Inspect the pages for clipping and unintended horizontal overflow. | No essential content is inaccessible.                 |

### TC-UI-003 — Verify mobile layout

| Field          | Details                                              |
| -------------- | ---------------------------------------------------- |
| Test Case ID   | TC-UI-003                                            |
| Requirement ID | REQ-021                                              |
| Module         | Responsive Design and Usability                      |
| Priority       | High                                                 |
| Test Type      | UI, Compatibility, Functional                        |
| Preconditions  | Browser responsive device emulation is available.    |
| Test Data      | Mobile viewports: 360 x 800 and 422 x 993 CSS pixels |

| Step | Action                                                             | Expected Result                                            |
| ---- | ------------------------------------------------------------------ | ---------------------------------------------------------- |
| 1    | Configure the first mobile viewport.                               | The intended viewport dimensions are active.               |
| 2    | Open the homepage.                                                 | The content adapts to the mobile viewport.                 |
| 3    | Navigate to the product catalog.                                   | Product cards and navigation remain usable.                |
| 4    | Configure a product and add it to the cart.                        | Product customization and cart controls remain functional. |
| 5    | Open the checkout page.                                            | Required fields and essential controls remain accessible.  |
| 6    | Inspect the pages for unintended overflow or overlapping elements. | No essential content is clipped or inaccessible.           |
| 7    | Repeat the checks using the second mobile viewport.                | The application remains usable at both tested dimensions.  |

Browser emulation does not replace testing on physical mobile devices.

### TC-UI-004 — Verify keyboard navigation

| Field          | Details                                       |
| -------------- | --------------------------------------------- |
| Test Case ID   | TC-UI-004                                     |
| Requirement ID | REQ-021                                       |
| Module         | Responsive Design and Usability               |
| Priority       | Medium                                        |
| Test Type      | Accessibility, Usability                      |
| Preconditions  | A desktop browser and keyboard are available. |
| Test Data      | Tab; Shift+Tab; Enter; Space                  |

| Step | Action                                                       | Expected Result                                           |
| ---- | ------------------------------------------------------------ | --------------------------------------------------------- |
| 1    | Open the homepage without using the mouse.                   | The page is accessible.                                   |
| 2    | Navigate through interactive elements using Tab.             | Interactive elements receive focus in a logical sequence. |
| 3    | Inspect the keyboard focus indicator.                        | The focused element can be identified visually.           |
| 4    | Navigate backward using Shift+Tab.                           | Reverse keyboard navigation works correctly.              |
| 5    | Activate applicable links and controls using Enter or Space. | Supported controls respond appropriately.                 |
| 6    | Navigate through the login and checkout forms.               | Essential form controls are reachable without a mouse.    |
| 7    | Inspect the workflow for keyboard traps.                     | The user can move away from interactive components.       |

This test is a preliminary accessibility assessment, not a complete WCAG conformance audit.

### TC-UI-005 — Verify form visual consistency

| Field          | Details                                                              |
| -------------- | -------------------------------------------------------------------- |
| Test Case ID   | TC-UI-005                                                            |
| Requirement ID | REQ-021                                                              |
| Module         | Responsive Design and Usability                                      |
| Priority       | Medium                                                               |
| Test Type      | UI, Usability                                                        |
| Preconditions  | The login, registration, contact, and checkout pages are accessible. |
| Test Data      | Empty forms; Valid input; Invalid input; Focused fields              |

| Step | Action                                                  | Expected Result                                                     |
| ---- | ------------------------------------------------------- | ------------------------------------------------------------------- |
| 1    | Open the login and registration pages.                  | The forms are displayed correctly.                                  |
| 2    | Inspect labels, input fields, buttons, and spacing.     | Related controls follow a consistent visual design.                 |
| 3    | Open the contact and checkout pages.                    | The forms are displayed correctly.                                  |
| 4    | Compare the appearance and alignment of related fields. | Unintended differences in styling and alignment are absent.         |
| 5    | Trigger representative validation errors.               | Error feedback is readable and associated with the relevant fields. |
| 6    | Inspect the forms at a mobile viewport.                 | The forms remain readable and usable.                               |

## 25. Security Testing

Requirement: REQ-022

All security tests must be performed exclusively against the authorized local Pizzashop environment using dedicated test accounts and fictional data. These tests are preliminary security checks and do not constitute a complete penetration test or security audit.

### TC-SEC-001 — Verify CSRF protection

| Field          | Details                                                                                    |
| -------------- | ------------------------------------------------------------------------------------------ |
| Test Case ID   | TC-SEC-001                                                                                 |
| Requirement ID | REQ-022                                                                                    |
| Module         | Security                                                                                   |
| Priority       | Critical                                                                                   |
| Test Type      | Negative, Security                                                                         |
| Preconditions  | An identified CSRF-protected state-changing endpoint and isolated test data are available. |
| Test Data      | Valid request; Request without CSRF token; Request with invalid CSRF token                 |

| Step | Action                                                               | Expected Result                                            |
| ---- | -------------------------------------------------------------------- | ---------------------------------------------------------- |
| 1    | Identify an application form that requires CSRF protection.          | The protected operation is documented.                     |
| 2    | Submit a valid request through the normal application workflow.      | The authorized operation succeeds.                         |
| 3    | Prepare an equivalent local test request without a valid CSRF token. | The negative test request is available.                    |
| 4    | Submit the request using the isolated test environment.              | The invalid request is rejected.                           |
| 5    | Repeat with an invalid CSRF token.                                   | The invalid token is rejected.                             |
| 6    | Inspect the affected test records.                                   | Rejected requests do not cause unauthorized state changes. |

Use Django's test client with CSRF enforcement enabled where appropriate.

### TC-SEC-002 — Verify SQL injection resistance

| Field          | Details                                                                             |
| -------------- | ----------------------------------------------------------------------------------- |
| Test Case ID   | TC-SEC-002                                                                          |
| Requirement ID | REQ-022                                                                             |
| Module         | Security                                                                            |
| Priority       | Critical                                                                            |
| Test Type      | Negative, Security                                                                  |
| Preconditions  | An isolated local test database and representative user-input fields are available. |
| Test Data      | Benign SQL-like input and special-character test strings                            |

| Step | Action                                                                                        | Expected Result                                                        |
| ---- | --------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| 1    | Identify representative login, search, or other database-backed input fields where available. | The selected test inputs are documented.                               |
| 2    | Record the expected behavior using normal test input.                                         | A functional baseline is established.                                  |
| 3    | Submit controlled SQL-like input to the selected fields.                                      | The input is treated as data or rejected appropriately.                |
| 4    | Inspect the application response.                                                             | No unintended database error or unauthorized data disclosure occurs.   |
| 5    | Inspect authentication and test data integrity.                                               | No authentication bypass or unauthorized database modification occurs. |
| 6    | Repeat for the remaining selected input fields.                                               | Each tested input is handled safely.                                   |

Supplement this check with code review of database queries and parameter handling. Passing selected input tests does not establish complete SQL injection resistance.

### TC-SEC-003 — Verify cross-site scripting resistance

| Field          | Details                                                                                     |
| -------------- | ------------------------------------------------------------------------------------------- |
| Test Case ID   | TC-SEC-003                                                                                  |
| Requirement ID | REQ-022                                                                                     |
| Module         | Security                                                                                    |
| Priority       | Critical                                                                                    |
| Test Type      | Negative, Security                                                                          |
| Preconditions  | Representative user-controlled text fields and their output locations have been identified. |
| Test Data      | Harmless HTML-like markers and controlled script-like test strings                          |

| Step | Action                                                                             | Expected Result                                                    |
| ---- | ---------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| 1    | Identify a user-controlled text field whose value is displayed by the application. | The input and output locations are documented.                     |
| 2    | Submit a harmless HTML-like test marker.                                           | The value is accepted as data or rejected appropriately.           |
| 3    | Inspect the corresponding rendered output.                                         | Untrusted content is escaped or sanitized as required.             |
| 4    | Repeat with a controlled non-destructive script-like test string.                  | The submitted content does not execute unintended browser code.    |
| 5    | Inspect any stored representation of the test value.                               | Stored content does not cause unintended execution when displayed. |
| 6    | Remove disposable test records after execution.                                    | The test environment is restored.                                  |

This test covers selected reflected and stored input locations. Additional output contexts require separate assessment.

### TC-SEC-004 — Verify sensitive configuration protection

| Field          | Details                                                                      |
| -------------- | ---------------------------------------------------------------------------- |
| Test Case ID   | TC-SEC-004                                                                   |
| Requirement ID | REQ-022                                                                      |
| Module         | Security                                                                     |
| Priority       | Critical                                                                     |
| Test Type      | Static Testing, Security, Configuration Review                               |
| Preconditions  | The local Git repository and sanitized configuration template are available. |
| Test Data      | Environment configuration; Git ignore rules; Repository history              |

| Step | Action                                                                   | Expected Result                                                                      |
| ---- | ------------------------------------------------------------------------ | ------------------------------------------------------------------------------------ |
| 1    | Inspect the repository ignore rules.                                     | Sensitive local configuration and database files are excluded as intended.           |
| 2    | Inspect tracked file names.                                              | The actual environment file and local database are not tracked.                      |
| 3    | Inspect the environment configuration template locally.                  | Only safe example values and placeholders are present.                               |
| 4    | Review tracked source files and documentation for exposed credentials.   | No active credentials are identified within the reviewed scope.                      |
| 5    | Review reachable Git history using appropriate secret detection methods. | No exposed active credentials are identified within the reviewed history.            |
| 6    | Inspect the collected evidence before publication.                       | No passwords, tokens, private keys, or sensitive customer information are disclosed. |

Record only sanitized findings. Never include actual credential values in test evidence or defect reports.

### TC-SEC-005 — Verify secure password storage

| Field          | Details                                                                                                 |
| -------------- | ------------------------------------------------------------------------------------------------------- |
| Test Case ID   | TC-SEC-005                                                                                              |
| Requirement ID | REQ-022                                                                                                 |
| Module         | Security                                                                                                |
| Priority       | Critical                                                                                                |
| Test Type      | Security, Data Validation, Configuration Review                                                         |
| Preconditions  | A dedicated local test account with a usable password and authorized database inspection access exists. |
| Test Data      | Known test password; Django password configuration                                                      |

| Step | Action                                                                       | Expected Result                                                   |
| ---- | ---------------------------------------------------------------------------- | ----------------------------------------------------------------- |
| 1    | Create a dedicated test account through the supported registration workflow. | The test account is created successfully.                         |
| 2    | Inspect the stored password representation without exposing its value.       | The password is not stored as plaintext.                          |
| 3    | Identify the configured password hashing algorithm.                          | An appropriate configured Django password hasher is used.         |
| 4    | Verify the password using Django's password verification mechanism.          | The valid test password is accepted.                              |
| 5    | Verify an incorrect password using the same mechanism.                       | The incorrect password is rejected.                               |
| 6    | Review the collected evidence.                                               | No plaintext passwords or complete password hashes are published. |

### TC-SEC-006 — Verify session invalidation after logout

| Field          | Details                                                                                    |
| -------------- | ------------------------------------------------------------------------------------------ |
| Test Case ID   | TC-SEC-006                                                                                 |
| Requirement ID | REQ-022, REQ-010                                                                           |
| Module         | Security                                                                                   |
| Priority       | Critical                                                                                   |
| Test Type      | Negative, Security                                                                         |
| Test Technique | State Transition Testing                                                                   |
| Preconditions  | A dedicated authenticated test account and a protected application endpoint are available. |
| Test Data      | Authenticated test session; Logged-out session                                             |

| Step | Action                                                                            | Expected Result                                                          |
| ---- | --------------------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| 1    | Authenticate using the dedicated test account.                                    | A valid authenticated session is established.                            |
| 2    | Open an identified protected application page.                                    | Authorized access succeeds.                                              |
| 3    | Retain the original session reference securely within the local test environment. | The pre-logout session can be checked without publishing its identifier. |
| 4    | Log out using the normal application workflow.                                    | The authenticated session is terminated.                                 |
| 5    | Attempt protected access using the original pre-logout session reference.         | The invalidated session does not restore authenticated access.           |
| 6    | Inspect the response for private account information.                             | No protected user-specific information is disclosed.                     |
| 7    | Authenticate again using valid credentials.                                       | A new valid authenticated session can be established.                    |

Do not publish session identifiers or authentication cookies in screenshots, logs, or test evidence.

## 26. Test Execution Status

All test cases in this document represent planned test procedures and expected results.

Formal execution results will be maintained separately in the test execution report.

Supported execution statuses:

- Not Run: The test case has not been executed.
- Pass: All applicable expected results have been satisfied.
- Fail: At least one applicable expected result has not been satisfied.
- Blocked: Execution cannot be completed because of an identified dependency or environmental limitation.
- Not Applicable: The test does not apply to the confirmed implementation or agreed testing scope.

Previously performed informal smoke checks must not automatically be recorded as formal passing test cases.

Each formal execution result should include the test case identifier, execution date, tested application version, environment, actual result, execution status, and supporting evidence or defect reference where applicable.

Record supplementary scenarios and automated runs separately from formal execution records. Equivalent or partial automated coverage does not automatically change formal case status. Preserve historical Cycle 01 results and the five additional formal cases recorded as Not Run.

## 27. Test Design Summary

| Metric                                | Value                                                                                         |
| ------------------------------------- | --------------------------------------------------------------------------------------------- |
| Original Cycle 01 designed test cases | 120                                                                                           |
| Post-Cycle 01 additional test cases   | 5                                                                                             |
| Total designed test cases             | 125                                                                                           |
| Functional modules and testing areas  | 22                                                                                            |
| Formal execution status               | Cycle 01 Completed — Post-Cycle Retesting                                                     |
| Testing approach                      | Risk-Based Testing                                                                            |
| Requirements traceability             | 100% design coverage - RTM synchronization completed                                          |
| Structural validation                 | Passed - December 21, 2026                                                                    |
| Defect reporting                      | Completed — Cycle 01                                                                          |
| Defect resolution | Partially Completed — 2 of 3 defects closed; BUG-PIZZA-001 remains New |

The test suite includes positive, negative, functional, integration, regression, usability, accessibility, compatibility, security, and end-to-end testing scenarios.

Test design techniques include Equivalence Partitioning, Boundary Value Analysis, Decision Table Testing, and State Transition Testing.

The test suite is intended for the local Pizzashop portfolio project. It does not represent a certification of production readiness, complete security coverage, or regulatory compliance.

Supplementary inventory: 5 password recovery scenarios. Automated inventory: 15 password recovery and 11 order authorization tests (26 distinct tests). These inventories are separate from the 125 formal cases and 179 formal associations.

## 28. Test Case Identification Convention

Each test case has a unique identifier following the format:

`TC-MODULE-NNN`

Where:

- TC identifies a test case.
- MODULE identifies the primary functional module or testing area.
- NNN represents a three-digit sequential number within the module.

Supplementary identifiers use `ST-PWD-NNN`. Automated references use `AT-PWD-NNN` and `AT-ORD-NNN`; order identifiers are external QA references to existing method names. These identifiers do not consume formal TC sequences.

### Module Prefixes

| Prefix    | Module                          | Test Cases |
| --------- | ------------------------------- | ---------: |
| TC-HOME   | Homepage and Navigation         |          6 |
| TC-CAT    | Product Catalog and Categories  |          6 |
| TC-PROD   | Product Customization           |          7 |
| TC-CART   | Shopping Cart                   |          7 |
| TC-DISC   | Discount Codes                  |          5 |
| TC-CHK    | Checkout                        |          6 |
| TC-COD    | Cash on Delivery                |          4 |
| TC-PAY    | Stripe Payments                 |          8 |
| TC-REG    | User Registration               |          6 |
| TC-AUTH   | Traditional Login and Logout    |          6 |
| TC-GOOG   | Google Authentication           |          4 |
| TC-FB     | Facebook Authentication         |          4 |
| TC-PWD    | Password Recovery               |          6 |
| TC-FAV    | Favorites Management            |          6 |
| TC-ORD    | Order Tracking                  |          8 |
| TC-STS    | Order Status Management         |          5 |
| TC-EMAIL  | Email Notifications             |          5 |
| TC-ACR    | Abandoned Cart Reminders        |          5 |
| TC-CON    | Contact Form                    |          4 |
| TC-ADM    | Administration Dashboard        |          6 |
| TC-UI     | Responsive Design and Usability |          5 |
| TC-SEC    | Security Testing                |          6 |
| **Total** | **22 modules**                  |    **125** |

### Identifier Maintenance Rules

- Every test case must have a unique identifier.
- Existing identifiers should remain stable throughout the testing lifecycle.
- Retired identifiers should not be reassigned to unrelated test cases.
- New test cases should use the next available sequential identifier within the appropriate module.
- Each test case must reference at least one valid requirement.
- Test case identifiers must remain consistent across the test case document, requirements traceability matrix, execution records, defect reports, and supporting evidence.

The original Cycle 01 test suite of 120 test cases was validated programmatically using PowerShell.

Five additional test cases were introduced following the resolution of BUG-PIZZA-003, bringing the total to 125 designed test cases.

The expanded test suite was validated programmatically using PowerShell on December 21, 2026.

### Identifier and Requirement Reference Validation Results

| Validation Check                                | Result  |
| ----------------------------------------------- | ------- |
| Total test case identifiers                     | 125     |
| Unique test case identifiers                    | 125     |
| Duplicate identifiers                           | 0       |
| Functional modules and testing areas            | 22      |
| Modules with valid identifier sequences         | 22      |
| Modules with invalid identifier sequences       | 0       |
| Defined requirements                            | 22      |
| Validly mapped test cases                       | 125     |
| Missing requirement references                  | 0       |
| Invalid requirement references                  | 0       |
| Multiple requirement fields                     | 0       |
| Covered requirements                            | 22      |
| Uncovered requirements                          | 0       |
| Test case mapping completeness                  | 100.00% |
| Requirements design coverage                    | 100.00% |
| Identifier and requirement reference validation | Passed  |

All 125 test case identifiers are unique, and all 22 modules contain consecutive identifier sequences.

All 125 test cases reference documented requirements, and all 22 requirements are associated with at least one designed test case.

These results confirm structural identifier integrity and requirements design coverage. They do not represent test execution coverage or functional test results.

Synchronization with the Requirements Traceability Matrix (RTM) was completed on 2026-12-21. All 179 requirement-to-test-case associations matched across 125 designed test cases and 22 requirements. Comprehensive semantic traceability review remains pending.

For requirement-to-test-case relationships, refer to the [Requirements Traceability Matrix](RTM.md).

## 29. Test Case Priority Distribution

Test cases are prioritized according to business impact, functional importance, security risks, and integration dependencies.

| Priority  | Test Cases | Percentage  |
| --------- | ---------- | ----------- |
| Critical  | 32         | 25.60%      |
| High      | 70         | 56.00%      |
| Medium    | 23         | 18.40%      |
| Low       | 0          | 0.00%       |
| **Total** | **125**    | **100.00%** |

### Priority Classification

| Classification | Equivalent Level | Description                                                 |
| -------------- | ---------------- | ----------------------------------------------------------- |
| Critical       | P1               | Essential business workflows and critical security controls |
| High           | P2               | Important functionality and integration workflows           |
| Medium         | P3               | Standard functionality, usability, and secondary workflows  |
| Low            | P4               | Lower-impact functionality and nonessential improvements    |

Test case execution priority is distinct from defect severity and defect resolution priority.

### Priority Validation Results

| Validation Check                      | Result     |
| ------------------------------------- | ---------- |
| Total test cases                      | 125        |
| Valid priority records                | 125        |
| Invalid priority values               | 0          |
| Missing priority values               | 0          |
| Multiple priority records             | 0          |
| Critical and High priority cases      | 102        |
| Critical and High priority percentage | 81.60%     |
| Structural priority validation        | Passed     |
| Validation date                       | 2026-12-21 |
| Validation method                     | PowerShell |

The expanded test suite was validated programmatically using PowerShell.

All 125 test cases contain exactly one valid priority value. No missing, invalid, or multiple priority records were identified.

The validated priority distribution matches the documented test design statistics.

Critical and High priority test cases represent 81.60% of the designed test suite, supporting the risk-based testing approach.

These results confirm structural priority integrity and do not represent test execution results.

### Execution Strategy

The test execution sequence follows a risk-based approach.

Critical and High priority test cases should generally be executed first, subject to functional dependencies, test data availability, and environmental readiness.

Medium and Low priority test cases should be executed according to the agreed testing scope and available resources.

The priority distribution represents planned testing activities and does not indicate successful test execution.

## 30. Supplementary Password Recovery Test Scenarios

These scenarios complement the formal password recovery cases. Use the QA preconditions in Section 3 and record actual results in TEST_EXECUTION.md.

### ST-PWD-001 — Empty email rejection

**Requirements:** REQ-013

**Preconditions:** Section 3 password recovery QA preconditions; valid unused reset link for confirmation scenarios where applicable.

**Procedure:** Submit the recovery form with an empty email field. Compare the QA email inventory before and after submission.

**Expected result:** Required-field feedback is displayed; no confirmation redirect or new email occurs.

### ST-PWD-002 — Invalid email format rejection

**Requirements:** REQ-013

**Preconditions:** Section 3 password recovery QA preconditions; valid unused reset link for confirmation scenarios where applicable.

**Procedure:** Submit a malformed email address and compare the email inventory.

**Expected result:** Invalid-format feedback is displayed; no confirmation redirect or new email occurs.

### ST-PWD-003 — Weak password rejection

**Requirements:** REQ-013, REQ-022

**Preconditions:** Section 3 password recovery QA preconditions; valid unused reset link for confirmation scenarios where applicable.

**Procedure:** Open a valid unused reset link and submit matching weak numeric passwords (for example, 12345). Verify account integrity.

**Expected result:** Minimum length, common-password and numeric-password validation reject the candidate. Existing password remains valid; the unused token remains valid. Similarity validation is not independently covered.

### ST-PWD-004 — Expired reset token rejection

**Requirements:** REQ-013, REQ-022

**Preconditions:** Section 3 password recovery QA preconditions; valid unused reset link for confirmation scenarios where applicable.

**Procedure:** Generate tokens at controlled timestamps around the configured timeout (259200 seconds in QA). Open an expired link and verify account integrity.

**Expected result:** Tokens at or below the timeout remain valid under controlled conditions; older tokens are rejected. Expired link shows invalid-link feedback without password fields; existing password remains valid.

### ST-PWD-005 — CSRF protection verification

**Requirements:** REQ-013, REQ-022

**Preconditions:** Section 3 password recovery QA preconditions; valid unused reset link for confirmation scenarios where applicable.

**Procedure:** Use a CSRF-enforcing client with a valid cookie. Submit recovery and valid confirmation forms with missing and mismatched POST tokens (four scenarios). Use controlled rollback for QA database checks.

**Expected result:** Each POST returns HTTP 403; no reset email is generated and account credentials and last login remain unchanged. Valid reset tokens remain valid after rejected confirmation submissions.

## 31. Automated Regression Test Inventory

### 31.1 Password Recovery

Source: `accounts/tests.py`. The first 11 methods belong to `PasswordResetTests`; the remaining four belong to `PasswordResetCSRFTests`.

| Reference  | Test method                                          | Related scenario | Requirements     |
| ---------- | ---------------------------------------------------- | ---------------- | ---------------- |
| AT-PWD-001 | `test_at_pwd_001_recovery_form_accessibility`        | TC-PWD-001       | REQ-013          |
| AT-PWD-002 | `test_at_pwd_002_registered_email_reset_request`     | TC-PWD-001       | REQ-013, REQ-017 |
| AT-PWD-003 | `test_at_pwd_003_unknown_email_reset_request`        | TC-PWD-002       | REQ-013, REQ-022 |
| AT-PWD-004 | `test_at_pwd_004_successful_password_reset`          | TC-PWD-003       | REQ-013, REQ-010 |
| AT-PWD-005 | `test_at_pwd_005_invalid_reset_token_rejection`      | TC-PWD-004       | REQ-013, REQ-022 |
| AT-PWD-006 | `test_at_pwd_006_previously_used_token_rejection`    | TC-PWD-005       | REQ-013, REQ-022 |
| AT-PWD-007 | `test_at_pwd_007_mismatched_password_rejection`      | TC-PWD-006       | REQ-013          |
| AT-PWD-008 | `test_at_pwd_008_empty_email_rejection`              | ST-PWD-001       | REQ-013          |
| AT-PWD-009 | `test_at_pwd_009_invalid_email_format_rejection`     | ST-PWD-002       | REQ-013          |
| AT-PWD-010 | `test_at_pwd_010_weak_password_rejection`            | ST-PWD-003       | REQ-013, REQ-022 |
| AT-PWD-011 | `test_at_pwd_011_expired_reset_token_rejection`      | ST-PWD-004       | REQ-013, REQ-022 |
| AT-PWD-012 | `test_at_pwd_012_recovery_missing_csrf_token`        | ST-PWD-005       | REQ-013, REQ-022 |
| AT-PWD-013 | `test_at_pwd_013_recovery_mismatched_csrf_token`     | ST-PWD-005       | REQ-013, REQ-022 |
| AT-PWD-014 | `test_at_pwd_014_confirmation_missing_csrf_token`    | ST-PWD-005       | REQ-013, REQ-022 |
| AT-PWD-015 | `test_at_pwd_015_confirmation_mismatched_csrf_token` | ST-PWD-005       | REQ-013, REQ-022 |

### 31.2 Order Authorization

Source: `order/tests.py`, class `OrderAuthorizationTests`. References retain the existing QA mapping.

| Reference  | Test method                                                |
| ---------- | ---------------------------------------------------------- |
| AT-ORD-001 | `test_user_can_access_own_order`                           |
| AT-ORD-002 | `test_user_cannot_access_other_users_order`                |
| AT-ORD-003 | `test_anonymous_user_cannot_access_registered_users_order` |
| AT-ORD-004 | `test_user_cannot_access_nonexistent_order`                |
| AT-ORD-005 | `test_guest_can_access_own_order`                          |
| AT-ORD-006 | `test_guest_cannot_access_other_guests_order`              |
| AT-ORD-007 | `test_user_cannot_initiate_payment_for_other_users_order`  |
| AT-ORD-008 | `test_user_cannot_access_other_users_payment_success`      |
| AT-ORD-009 | `test_user_can_initiate_payment_for_own_order`             |
| AT-ORD-010 | `test_user_can_confirm_payment_for_own_order`              |
| AT-ORD-011 | `test_guest_checkout_assigns_order_to_session`             |

### 31.3 Execution Scope and Limitations

Run the targeted password recovery suite with `python manage.py test accounts.tests --settings=pizzashop.settings_qa --verbosity=2 --noinput` and the full discovered suite with `python manage.py test --settings=pizzashop.settings_qa --verbosity=2 --noinput`.

The inventory contains 26 distinct automated tests. Repeated runs are execution records, not additional tests. Local file-based and in-memory email checks do not establish SMTP delivery. Mocked Stripe checks do not establish a new Sandbox transaction. These tests do not establish exhaustive security, timing-side-channel, or production readiness coverage. Supplementary and automated requirement references are separate from the 179 formal associations. See [Test Execution](TEST_EXECUTION.md) and [RTM](RTM.md) for results and traceability.

## BUG-PIZZA-002 — Post-integration verification and closure (2026-12-24)

| Item | Result |
| --- | --- |
| Corrective commit | `4a1019b3ddeb34db3b5d7811ed7b39dcfd7c2199` |
| Implementation pull request | [PR #3](https://github.com/mariannistor81/pizza-shop/pull/3), merged into main |
| Integrated application commit | `e623f53b5ab7c8834c7aaa1706f3c4178e9e6a7b` |
| Documentation branch | `docs/BUG-PIZZA-002-integration` |
| QA system check | PASS, zero issues |
| Pre-commit full regression | 26/26 PASS, exit code 0 |
| Post-integration full regression | 26/26 PASS, exit code 0, 19.016 seconds |
| Post-integration repository | Clean; local main matched origin/main |
| Defect disposition | Closed within verified local QA scope, 2026-12-24 |

The four historical BUG-PIZZA-002 automated runs remain 82/82 executions in 61.466 seconds. Including the two additional full runs, cumulative results are 134/134 executions across six runs and 26 distinct tests (15 password recovery, including four CSRF tests, and 11 order authorization). The pre-commit duration is not recorded here; no cumulative six-run duration is asserted. Historical formal execution remains 114/125 (91.20%), with 112 Pass, two Fail, six Blocked and five Not Run; historical pass rate is 98.25%. The 125 formal cases, 22 requirements and 179 formal associations are unchanged.

BUG-PIZZA-001 remains New (Medium); BUG-PIZZA-002 and BUG-PIZZA-003 are Closed (High). Closure and verified correction rates are both 2/3 (66.67%). The reported register contains no unresolved Critical or High defect; this does not establish absence of undiscovered defects. Release remains **NO-GO**, including because expanded formal execution is below 95% and outstanding verification remains.

Consolidated physical integrity passed 56/56; automated documentation checks initially passed 116/119, with three extraction failures reconciled by 9/9 corrective checks (the document ID TC-PIZZA-001 was not a formal case). Prior reviews were reused; no independent comprehensive semantic audit or CI approval is claimed. Real SMTP, production, comprehensive security and code coverage remain unverified; Stripe automated interactions were mocked. Three pre-existing djLint H021 findings in login.html remain outside scope. Historical evidence inventory remains 11 available of 12 references; no new evidence file is claimed for the two additional runs. This revision records the closure decision; its own publication and formal approval are separate activities.

## BUG-PIZZA-001 — Local corrective verification (2026-12-24)

**Current status: Retest Passed – Pending Integration.** This section supersedes earlier point-in-time BUG-PIZZA-001 status and outstanding-action statements; historical records are retained. BUG-PIZZA-002 and BUG-PIZZA-003 remain Closed. Verified corrective progress is 3/3 (100%); formal closure remains 2/3 (66.67%). No corrective commit, merge or post-integration verification is claimed.

| Item | Result |
| --- | --- |
| Correction branch | `fix/BUG-PIZZA-001` |
| Branch baseline | `1099bdd` |
| Local QA | Django QA settings; SQLite; browser at 127.0.0.1:8001 |
| Targeted automated run | 24/24 PASS, 0.287 s, exit 0 |
| Full automated run | 50/50 PASS, 20.795 s, exit 0; zero system-check issues |
| Cumulative automated | 74/74 executions, 21.082 s, 50 distinct tests |
| Manual confirmation | 9/9 PASS, tester-reported |
| Approved acceptance criteria | 8/8 verified within executed scope |
| Supplementary screenshots | 4/4 visually verified |
| New confirmed defects | None reported |

Historical Cycle 01 metrics remain 114 executed, 112 Pass, two Fail, six Blocked, five Not Run; expanded execution 114/125 (91.20%), historical pass rate 98.25%. The 125 formal cases, 22 requirements and 179 formal associations remain unchanged. **Release: NO-GO** (expanded formal execution below 95%; outstanding verification and integration). No full formal regression, production validation, live SMTP or new live Stripe verification is claimed. Automated Stripe interactions are mocked. No code coverage or independent comprehensive semantic audit is claimed.

### Supplementary manual scenarios

Preconditions: isolated QA, valid QADISC10 (10%), QADISC20 (20%), QAFIX80 (80 RON); INVALIDQA999 verified absent. Use independent sessions for isolation and fictitious data for cash checkout.

| ID | Scenario | Procedure and expected result | AT-DISC suffixes | Screenshot references | Reported result |
| --- | --- | --- | --- | --- | --- |
| ST-DISC-001 | Explicit removal | Apply 10%; remove code; retain items and restore subtotal. | 001, 004, 005, 017 | EV-002, EV-003 | PASS |
| ST-DISC-002 | Valid replacement | Replace 10% with 20%; no stacking. | 006, 017 | EV-004 | PASS |
| ST-DISC-003 | Invalid replacement | Submit unknown code; retain valid code and total. | 007–010, 024 | EV-005 | PASS |
| ST-DISC-004 | Repeated application | Reapply same code; no compounding. | 003 | None | PASS |
| ST-DISC-005 | Partial removal | Remove one of two distinct items; retain discount. | 013 | None | PASS |
| ST-DISC-006 | Fixed discount AJAX | Reduce subtotal from above 80 RON to below 80; discount equals subtotal and total zero without manual refresh. | 018, 019 | None | PASS |
| ST-DISC-007 | Empty cart reset | Remove all items and add a new item; old code absent. | 011, 012, 014 | None | PASS |
| ST-DISC-008 | Session isolation | Use independent browser profiles; no discount transfer. | 015 | None | PASS |
| ST-DISC-009 | Checkout and order persistence | Remove discount, check checkout, submit QA cash order; no removed discount in order details. | 020 (checkout GET only) | None | PASS |

Manual results were reported without individual observed amounts or order ID. Screenshots were collected subsequently, not during the initial run. ST-DISC-004–009 have no dedicated screenshots.

### Automated inventory — cart/tests.py

| ID | Test method | Class | Full run |
| --- | --- | --- | --- |
| AT-DISC-001 | `test_at_disc_001_valid_percentage_discount` | CartDiscountTests | PASS |
| AT-DISC-002 | `test_at_disc_002_valid_fixed_discount` | CartDiscountTests | PASS |
| AT-DISC-003 | `test_at_disc_003_repeated_application` | CartDiscountTests | PASS |
| AT-DISC-004 | `test_at_disc_004_explicit_removal` | CartDiscountTests | PASS |
| AT-DISC-005 | `test_at_disc_005_removal_preserves_cart_and_note` | CartDiscountTests | PASS |
| AT-DISC-006 | `test_at_disc_006_valid_replacement` | CartDiscountTests | PASS |
| AT-DISC-007 | `test_at_disc_007_unknown_replacement` | CartDiscountTests | PASS |
| AT-DISC-008 | `test_at_disc_008_inactive_replacement` | CartDiscountTests | PASS |
| AT-DISC-009 | `test_at_disc_009_expired_replacement` | CartDiscountTests | PASS |
| AT-DISC-010 | `test_at_disc_010_empty_replacement` | CartDiscountTests | PASS |
| AT-DISC-011 | `test_at_disc_011_last_product_removal` | CartDiscountTests | PASS |
| AT-DISC-012 | `test_at_disc_012_quantity_updated_to_zero` | CartDiscountTests | PASS |
| AT-DISC-013 | `test_at_disc_013_partial_product_removal` | CartDiscountTests | PASS |
| AT-DISC-014 | `test_at_disc_014_empty_cart_application` | CartDiscountTests | PASS |
| AT-DISC-015 | `test_at_disc_015_session_isolation` | CartDiscountTests | PASS |
| AT-DISC-016 | `test_at_disc_016_get_removal_rejected` | CartDiscountTests | PASS |
| AT-DISC-017 | `test_at_disc_017_discount_controls_visible` | CartDiscountTests | PASS |
| AT-DISC-018 | `test_at_disc_018_ajax_quantity_recalculation` | CartDiscountTests | PASS |
| AT-DISC-019 | `test_at_disc_019_ajax_removal_recalculation` | CartDiscountTests | PASS |
| AT-DISC-020 | `test_at_disc_020_checkout_after_removal` | CartDiscountTests | PASS |
| AT-DISC-021 | `test_at_disc_021_missing_removal_csrf_token` | CartDiscountCSRFTests | PASS |
| AT-DISC-022 | `test_at_disc_022_mismatched_removal_csrf_token` | CartDiscountCSRFTests | PASS |
| AT-DISC-023 | `test_at_disc_023_valid_removal_csrf_token` | CartDiscountCSRFTests | PASS |
| AT-DISC-024 | `test_at_disc_024_missing_replacement_csrf_token` | CartDiscountCSRFTests | PASS |

The full suite also includes 15 password recovery and 11 order authorization tests. Cart fixtures use Beverage and seeded sessions; checkout AT-DISC-020 verifies GET context, not persisted order creation. Browser and cash order results are tester-reported.

### Approved acceptance criteria and corrective traceability

| ID | Criterion | AT-DISC suffixes | ST-DISC suffixes | Result |
| --- | --- | --- | --- | --- |
| AC-001 | Explicit removal | 004, 005, 017 | 001 | PASS |
| AC-002 | Valid replacement | 006, 017 | 002 | PASS |
| AC-003 | Invalid replacement preserves valid code | 007–010, 024 | 003 | PASS |
| AC-004 | Immediate recalculation | 004, 006, 018–020 | 001, 002, 005, 006, 009 | PASS |
| AC-005 | Empty cart reset | 011, 012, 014 | 007 | PASS |
| AC-006 | Partial removal preserves discount | 013 | 005 | PASS |
| AC-007 | Session isolation | 015 | 008 | PASS |
| AC-008 | POST and CSRF protection | 016, 021–024 | Not required | PASS |

### Remaining controls

Validate documentation and evidence installation, review exact Git scope and whitespace, perform pre-commit verification as appropriate, commit and integrate through the review workflow, then verify the integrated main baseline and record closure separately. Revision approval remains pending. Historical five Not Run formal cases and broader release verification remain outstanding.

## BUG-PIZZA-001 — Integration and closure record (2026-12-24)

**Defect disposition: Closed — post-integration verification passed.** This record supersedes all earlier point-in-time defect statuses, counts and pending integration actions. Publication and approval of this documentation revision remain pending; formal closure is effective upon its approved integration. BUG-PIZZA-002 and BUG-PIZZA-003 remain Closed.

| Verification | Result |
| --- | --- |
| Corrective commit | `141014c39a5210de89942e9c883847176348c872` |
| Integration PR | [#5](https://github.com/mariannistor81/pizza-shop/pull/5) |
| Merge commit | `5966a3d953820954df81300062f9fc9c1a167fb4` |
| Integration date | 2026-12-24 16:10:18 EET |
| Main synchronization, ancestry and tree equality | PASS |
| Integrated scope | 17/17 files; +1065 / -19 |
| Documentation and evidence integrity | 12/12 PASS (11 exact, one LF-normalized) |
| Pre-commit validation | 102/102 reconciled (101 initial passes plus corrected D05) |
| Post-integration regression | 50/50 PASS, 20.980 s, exit 0 |
| Django system check | Zero issues |
| Working tree | Clean |
| BUG-PIZZA-001 cumulative automated executions | 124/124 PASS, 42.062 s across three runs |
| Project cumulative automated executions | 280/280 PASS (22 + 134 + 124) |
| Distinct automated tests | 50 (24 cart, 15 password recovery, 11 order authorization) |
| Corrective solutions integrated and verified | 3/3 (100%) |
| Defect closure after publication of this revision | 3/3 (100%); zero open defects in the identified register |
| Release recommendation | NO-GO |

DOC-OBS-003 was resolved before commit: AT-DISC-002 was added to the RTM AC-004 and ST-DISC-006 mappings; all 24 automated references were verified. AT-DISC-002 supports fixed-discount calculation, while AT-DISC-018/019 verify AJAX recalculation. GIT-OBS-001 was resolved by byte comparison: the full regression log differs from the original archive only by CRLF-to-LF normalization. Repository log SHA-256: `4E9E608B584D1D3800D24A788132B358D768E89A1C8281DE6A3205D75B2D3771`.

The post-integration log `BUG-PIZZA-001_post_integration_20261224.txt` was reviewed in full and retained externally; no additional repository evidence file is claimed in this six-document revision. All 50 individual tests passed using an in-memory SQLite test database. No GitHub CI checks or independent reviews were reported. Manual confirmation remains 9/9 tester-reported, and acceptance criteria remain 8/8 verified within scope. No new manual or live Stripe execution is claimed.

Historical Cycle 01 results remain unchanged: 125 formal cases, 22 requirements, 179 associations, 114 executed (112 Pass, 2 Fail), 6 Blocked and 5 Not Run. Expanded formal execution remains 91.20%, below the 95% threshold; historical pass rate remains 98.25%. Corrective executions are not substituted for formal execution metrics. No exact formal TC-DISC-005 rerun, comprehensive code coverage, production validation, live SMTP or independent semantic audit is claimed. Release remains **NO-GO** pending outstanding formal execution and release verification. Absence of open identified defects does not establish absence of undiscovered defects.

Remaining actions: validate and publish this documentation-only revision, synchronize main and safely remove temporary branches. No further automated regression is planned for an exclusively documentation-only integration with unchanged application tree.

## Final QA Validation and Release Readiness Assessment — 2026-12-26

**Application baseline evaluated:** `5b47099bf48be57b872f841ab6020a4f4d389748` (main), clean before and after the reported runs. **Date:** 2026-12-26. **Scope:** local portfolio QA. **Approval status:** Marian Nistor explicitly approved the Local QA reconciliation, technical adaptations, historical carry-forward and documented limitations on 2026-12-26. Documentation-only PR review and integration remain pending.

The approved formal catalog remains 125 unique cases, with identifiers, priorities, requirements, original procedures and historical statuses unchanged. Technical procedures were adapted to the requested automated local workflow. These dispositions are approved for the Local QA scope; Cycle 01 remains unchanged.

| Formal case | Expanded historical status | Approved Local QA disposition | Final QA evidence |
| --- | --- | --- | --- |
| TC-DISC-005 | Blocked | PASS (technical) | QA-FINAL-05A: fresh cart 100 RON; QA10 twice; discount 10 RON and total 90 RON after each application. |
| TC-PWD-001 | Fail | PASS (adapted Local QA) | AT-PWD-001/002, QA-FINAL-05A: login recovery link, one captured file email, recipient and valid link; real SMTP not tested. |
| TC-PWD-002 | Blocked | PASS (adapted Local QA) | AT-PWD-003, QA-FINAL-05A: generic confirmation for known/unknown; no email file for unknown. Real SMTP not tested. |
| TC-PWD-003 | Blocked | PASS (technical) | AT-PWD-004: reset form, matching password, old login rejected and new login accepted. |
| TC-PWD-004 | Blocked | PASS (technical) | AT-PWD-005: mutated token rejected, password unchanged. |
| TC-PWD-005 | Blocked | PASS (technical) | AT-PWD-006, QA-FINAL-05A: used token rejected, updated password authenticates. |
| TC-PWD-006 | Blocked | PASS (technical) | AT-PWD-007, QA-FINAL-05A: mismatch rejected, original password authenticates. |
| TC-ORD-005 | Fail | PASS (technical) | QA-FINAL-04C: separate fictional orders and authenticated sessions; cross-owner 404, no fixture private values, own orders 200. |
| TC-ORD-006 | Not Run | PASS (technical) | QA-FINAL-04C: existing registered order; independent anonymous session 404, no fixture private values. |
| TC-ORD-007 | Not Run | PASS (technical) | QA-FINAL-04C: guest COD checkout created and repeat same-session requests 200 with item visible. |
| TC-ORD-008 | Not Run | PASS (technical) | QA-FINAL-04C: originating guest session 200; independent client 404, no fixture private values. |
| TC-PAY-007 | Not Run | PASS (technical) | QA-FINAL-04C: simulated unpaid online order; anonymous and other-customer requests 404, no monitored Stripe creation call, unchanged stored state. |
| TC-PAY-008 | Not Run | PASS (technical) | QA-FINAL-04C: four anonymous/other-customer and paid/unpaid combinations; 404; no monitored Stripe retrieval call; states unchanged. |

112 other formal cases retain their historical Pass status; TC-PAY-002 is included in that group but requires supplementary full Stripe test-mode verification. Technical order cases use fictional checkout data, independent Django Client sessions and simulated payment states. Password recovery uses local file/in-memory email; actual SMTP delivery is not demonstrated.

| Measure | Cycle 01 (original scope) | Expanded historical catalog | Approved Local Final QA reconciliation |
| --- | ---: | ---: | ---: |
| Formal cases | 120 | 125 | 125 |
| Pass | 112 | 112 | 125 |
| Fail | 2 | 2 | 0 |
| Blocked | 6 | 6 | 0 |
| Not Run | 0 | 5 | 0 |
| Not Applicable | 0 | 0 | 0 |
| Executed (Pass + Fail) | 114 | 114 | 125 |
| Execution rate | 95.00% | 91.20% | 100.00% |
| Pass rate | 98.25% | 98.25% | 100.00% |

The approved Local Final QA reconciliation carries forward 112 historical Pass results and assigns 13 adapted technical Pass dispositions based on the Final QA evidence. It does **not** represent a new full 125-case cycle or acceptance testing of production. The historical Cycle 01 and expanded-catalog records remain unchanged. The supplementary TC-PAY-002 end-to-end rerun remains outstanding; its Pass is historical only. The release owner explicitly accepted this reconciliation for Local QA on 2026-12-26.

**Final release decision (owner-approved, 2026-12-26): GO for controlled Local QA & Portfolio Demonstration** using fictional data and non-live services. The owner explicitly accepted the technical adaptations, 112 historical Pass results carried forward, and documented residual risks. **NO-GO for unrestricted production release.** This is a scope-limited decision, not production deployment approval or evidence of complete acceptance coverage.
