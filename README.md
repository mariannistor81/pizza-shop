# 🍕 Pizza Shop

Full-Stack Python & Django E-Commerce Application | Backend Development & Software Quality Assurance

![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-6.0-092E20?logo=django)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite)
![Stripe](https://img.shields.io/badge/Payments-Stripe-635BFF?logo=stripe&logoColor=white)
![Git](https://img.shields.io/badge/Version_Control-Git-F05032?logo=git&logoColor=white)
![License](https://img.shields.io/badge/License-Proprietary-red)

## Project Overview

Pizza Shop is a personal full-stack e-commerce web application developed using Python and Django to simulate a real-world online food ordering platform.

The project focuses on backend development, relational database modelling, business logic implementation, user authentication, third-party service integration, and software maintainability.

The application provides an interactive product catalog, customizable products, shopping cart management, discount codes, checkout functionality, order tracking, Stripe payment integration, email notifications, and administrative tools.

The project also includes a dedicated QA environment and comprehensive software testing documentation, demonstrating a structured approach to software development, defect identification, and quality assurance.

This application was developed for educational and professional portfolio purposes.

## Application Screenshots

### Homepage

Landing page with promotional banners, featured products and navigation.

![Homepage](docs/screenshots/homepage.png)

### Product Catalog Preview

Categorized food menu with product images, prices, ratings and favorites.

![Product Catalog](docs/screenshots/product-catalog.png)

### Product Details

Product customization with size selection, additional toppings, drinks and quantity.

![Product Details](docs/screenshots/product-details.png)

### Shopping Cart Preview

Shopping cart with quantity management, price calculation, discount codes and delivery notes.

![Shopping Cart](docs/screenshots/shopping-cart.png)

### Checkout

Order summary, payment methods, delivery options and customer information form.

![Checkout](docs/screenshots/checkout.png)

### Authentication Preview

Traditional authentication, Google and Facebook sign-in options, registration and password recovery.

![User Authentication](docs/screenshots/login.png)

### Favorites

Personalized collection of saved products for authenticated users.

![Favorites](docs/screenshots/favorites.png)

### Order Tracking

Order confirmation, delivery information and visual order status tracking.

![Order Tracking](docs/screenshots/order-tracking.png)

### Administration Dashboard

Django administration interface for managing products, users, orders, discounts and application settings.

![Administration Dashboard](docs/screenshots/admin-dashboard.png)

### Responsive Mobile View

Mobile layout demonstrated using Chrome DevTools at a viewport of 422 × 993 pixels.

![Responsive Mobile View](docs/screenshots/mobile-view.png)

## Key Features

### Product Catalog

- Product browsing by category and product type
- Multiple product size options
- Customizable toppings
- Product images and detailed descriptions
- Customer reviews with administrator moderation
- AJAX-based favorites management

### User Authentication

- User registration and login
- User profile and delivery address management
- Google OAuth authentication
- Facebook OAuth integration
- Personal order history
- Role-based administrative access

### Shopping Cart

- Session-based shopping cart
- Dynamic quantity updates using AJAX
- Product removal without page reload
- Percentage-based and fixed-amount discount codes
- Abandoned cart reminders

### Checkout & Payments

- Customer and delivery information
- Automatic checkout data population from user profiles
- Cash on delivery
- Card payment on delivery
- Stripe-hosted online checkout
- Server-side payment verification
- Order confirmation and status tracking

### Notifications & Administration

- Email notifications for order status changes
- Automated abandoned cart reminders
- Customer contact form
- Administrative responses to customer messages
- Product, category, user, and order management
- Configurable reminder settings through Django Admin

## Technology Stack

| Component               | Technology                            |
| ----------------------- | ------------------------------------- |
| Programming Language    | Python 3.14                           |
| Backend Framework       | Django 6.0                            |
| Frontend                | HTML, CSS, JavaScript                 |
| Dynamic Interactions    | AJAX                                  |
| Database                | SQLite                                |
| Authentication          | Django Authentication, django-allauth |
| Social Authentication   | Google OAuth, Facebook OAuth          |
| Payment Integration     | Stripe Checkout                       |
| Email Services          | SMTP                                  |
| Image Processing        | Pillow                                |
| Icons                   | Django Icons                          |
| Database Documentation  | DBML                                  |
| Version Control         | Git & GitHub                          |
| Development Environment | PyCharm, Visual Studio Code           |

## Project Structure

```text
pizza-shop/
├── accounts/              # Authentication and user profiles
├── cart/                  # Shopping cart and reminders
├── contact/               # Customer contact management
├── order/                 # Checkout, payments and orders
├── pizzashop/             # Core Django configuration
├── product/               # Products, categories and reviews
├── static/                # CSS, JavaScript and static assets
├── templates/             # HTML templates
├── .env.example           # Environment configuration template
├── .gitattributes         # Git file normalization
├── .gitignore             # Git exclusion rules
├── manage.py              # Django management utility
├── pizzashop_schema.dbml   # Database schema
├── requirements.txt       # Python dependencies
├── LICENSE                # Proprietary license
└── README.md              # Project documentation
```

## Application Architecture & Development Highlights

The application follows Django's Model-View-Template (MVT) architectural pattern and is organized into separate Django applications with distinct functional responsibilities.

### Architecture Overview

| Layer             | Responsibility                                                           |
| ----------------- | ------------------------------------------------------------------------ |
| Presentation      | Django templates, HTML, CSS and JavaScript                               |
| Request Handling  | Django URL routing and views                                             |
| Business Logic    | Product customization, cart calculations, discounts and order processing |
| Data Access       | Django ORM, models and database queries                                  |
| Data Storage      | SQLite relational database                                               |
| External Services | Stripe Checkout, OAuth providers and SMTP                                |
| Administration    | Django administration interface                                          |
| Quality Assurance | Isolated QA environment and structured test documentation                |

### Django Application Modules

| Module      | Responsibility                                                                              |
| ----------- | ------------------------------------------------------------------------------------------- |
| `accounts`  | User authentication, registration, profiles and account-related functionality               |
| `product`   | Product catalog, categories, product sizes, toppings, beverages, favorites and reviews      |
| `cart`      | Shopping cart management, pricing calculations, discount codes and abandoned cart reminders |
| `order`     | Checkout, order creation, payment integration, order tracking and status notifications      |
| `contact`   | Customer contact forms and message management                                               |
| `pizzashop` | Project configuration, URL routing and environment-specific settings                        |

### Planned Backend Enhancements

The application implements backend functionality using Django views, models, forms, URL routing, and session management.

Development highlights include:

- Modular Django application organization.
- Relational database models and relationships.
- Database schema management through Django migrations.
- Product customization and dynamic pricing calculations.
- Session-based shopping cart management.
- Discount code validation and price calculations.
- Checkout and order processing workflows.
- User authentication and account management.
- Order status management and email notifications.
- Administrative management of application data.

### Database and ORM

Django ORM is used to manage application data and relational database operations.

The data model includes:

- Product types and categories.
- Products, sizes, toppings and beverages.
- User accounts and profiles.
- Favorites and reviews.
- Discount codes.
- Orders and order items.
- Abandoned cart snapshots.
- Customer contact messages.

Database migrations provide a structured mechanism for managing schema changes throughout development.

### External Service Integrations

The application integrates several external services:

- Google OAuth authentication.
- Facebook OAuth authentication.
- Stripe Checkout for online payments.
- SMTP-based email notifications.

Payment functionality was validated using Stripe Test Mode. Social authentication was tested using dedicated QA configurations.

### Configuration and Development Environment

The project uses environment-based configuration to separate credentials and sensitive settings from source code.

Development and QA practices include:

- Python virtual environments.
- Dependency management through `requirements.txt`.
- Git and GitHub version control.
- Environment-specific Django settings.
- Isolated QA database and media storage.
- Local email capture for QA validation.
- Reusable QA test data through a Django management command.
- Technical documentation and requirements traceability.

### Software Quality and Maintainability

Software testing is integrated into the development workflow through structured test planning, manual test execution, defect reporting, and technical validation.

The completed QA Cycle 01 provides a documented baseline for future defect remediation, refactoring, automated testing, and regression testing.

The application remains a portfolio project and is not currently recommended for unrestricted production deployment.

## Installation & Local Setup

The following instructions are intended for authorized users.

### 1. Clone the Repository

```bash
git clone https://github.com/mariannistor81/pizza-shop.git
cd pizza-shop
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

On macOS or Linux:

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure Environment Variables

On Windows:

```powershell
Copy-Item .env.example .env
```

On macOS or Linux:

```bash
cp .env.example .env
```

Configure the required credentials for the external services you intend to use.

### 5. Apply Database Migrations

```bash
python manage.py migrate
```

### 6. Create an Administrator Account

```bash
python manage.py createsuperuser
```

### 7. Start the Development Server

```bash
python manage.py runserver
```

Application: <http://127.0.0.1:8000/>

Administration panel: <http://127.0.0.1:8000/admin/>

The local SQLite database and uploaded media files are excluded from version control. A fresh installation requires database initialization and product data configuration.

## Environment Variables

External services are configured through environment variables.

| Variable               | Purpose                         |
| ---------------------- | ------------------------------- |
| EMAIL_HOST             | SMTP server                     |
| EMAIL_PORT             | SMTP port                       |
| EMAIL_USE_TLS          | TLS configuration               |
| EMAIL_HOST_USER        | SMTP account                    |
| EMAIL_HOST_PASSWORD    | SMTP application password       |
| DEFAULT_FROM_EMAIL     | Default sender address          |
| GOOGLE_CLIENT_ID       | Google OAuth client identifier  |
| GOOGLE_CLIENT_SECRET   | Google OAuth client secret      |
| FACEBOOK_CLIENT_ID     | Facebook application identifier |
| FACEBOOK_CLIENT_SECRET | Facebook application secret     |
| STRIPE_PUBLISHABLE_KEY | Stripe publishable key          |
| STRIPE_SECRET_KEY      | Stripe secret key               |

Never commit real credentials to version control. Use `.env.example` exclusively as a configuration template.

## Testing & Quality Assurance

The project includes a completed formal QA testing cycle based on a
structured, risk-based testing approach.

Testing was performed in an isolated QA environment using fictional
test data, controlled authentication configurations and Stripe Test Mode.

### Formal QA Results — Cycle 01

| Metric                           | Result |
| -------------------------------- | -----: |
| Documented Requirements          |     22 |
| Designed Test Cases              |    120 |
| Test Suites                      |     22 |
| Requirement-to-Test Associations |    167 |
| Requirements Design Coverage     |   100% |
| Test Case Status Coverage        |   100% |
| Smoke Tests Passed               |  12/12 |
| Passed Test Cases                |    112 |
| Failed Test Cases                |      2 |
| Blocked Test Cases               |      6 |
| Not Run                          |      0 |
| Execution Rate                   | 95.00% |
| Pass Rate                        | 98.25% |
| Reported Defects                 |      3 |

The pass rate is calculated using executed test cases only.
Blocked test cases are excluded from the pass rate calculation.

Requirements design coverage represents documented traceability,
not successful execution or complete functional coverage.

### Risk-Based Test Distribution

| Priority  | Planned |    Pass |  Fail | Blocked |
| --------- | ------: | ------: | ----: | ------: |
| Critical  |      28 |      27 |     1 |       0 |
| High      |      69 |      62 |     1 |       6 |
| Medium    |      23 |      23 |     0 |       0 |
| Low       |       0 |       0 |     0 |       0 |
| **Total** | **120** | **112** | **2** |   **6** |

Critical and High priority test cases represent 80.83%
of the planned test scope.

### QA Documentation

The complete QA documentation is available in the
[QA directory](docs/qa/).

| Document                                              | Description                                                |
| ----------------------------------------------------- | ---------------------------------------------------------- |
| [Test Plan](docs/qa/TEST_PLAN.md)                     | Testing strategy, scope, risks and exit criteria           |
| [Manual Test Cases](docs/qa/TEST_CASES.md)            | 120 structured test cases                                  |
| [Requirements Traceability Matrix](docs/qa/RTM.md)    | Requirement-to-test-case mappings                          |
| [Test Execution Report](docs/qa/TEST_EXECUTION.md)    | Actual results across 22 test suites                       |
| [Defect Reports](docs/qa/BUG_REPORTS.md)              | Reproduction steps, severity and priority                  |
| [Test Summary Report](docs/qa/TEST_SUMMARY_REPORT.md) | Quality metrics, residual risks and release recommendation |

### Testing Types

- Smoke Testing
- Functional Testing
- Integration Testing
- End-to-End Testing
- Regression Testing
- Negative Testing
- Exploratory Testing
- Usability Testing
- Responsive Design Testing
- Basic Security and Access Control Testing

### Test Design Techniques

- Equivalence Partitioning
- Boundary Value Analysis
- Decision Table Testing
- State Transition Testing
- Error Guessing
- Checklist-Based Testing
- Risk-Based Test Prioritization
- Static Testing

### Technical Validation

The following technical checks were performed successfully:

```bash
python -m pip check
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py migrate --plan
python manage.py check --settings=pizzashop.settings_qa
python manage.py check --settings=pizzashop.settings_qa_https
```

Additional validation included:

- Database backup and SHA-256 integrity verification.
- Isolated QA database and media storage.
- Local email capture.
- Stripe test-mode credential protection.
- Dedicated Google and Facebook QA configurations.
- CSRF protection verification.
- Selected SQL injection and XSS checks.
- Password hashing and session invalidation verification.
- Git repository and sensitive configuration checks.

### Isolated QA Environment

The project provides a dedicated QA configuration and a reusable
management command for generating fictional test data.

Initialize the QA database:

```bash
python manage.py migrate --settings=pizzashop.settings_qa
```

Generate QA test data:

```bash
python manage.py seed_qa_data --settings=pizzashop.settings_qa
```

Create a local QA administrator:

```bash
python manage.py createsuperuser --settings=pizzashop.settings_qa
```

Start the isolated QA server:

```bash
python manage.py runserver 127.0.0.1:8001 --settings=pizzashop.settings_qa
```

QA application URL: <http://127.0.0.1:8001/>

The QA environment uses:

- A separate SQLite database.
- A separate media directory.
- Local email capture instead of real email delivery.
- Dedicated session and CSRF cookies.
- Disabled automatic abandoned cart reminders.
- Stripe test-mode credentials only.
- Optional dedicated OAuth credentials stored in an ignored `.env.qa` file.

Product images, administrator accounts and external provider
credentials require separate local preparation.

Optional HTTPS testing requires a trusted reverse proxy and
appropriate local configuration.

### Defect Summary

| Defect ID     | Description                                   | Severity | Priority |
| ------------- | --------------------------------------------- | -------- | -------- |
| BUG-PIZZA-001 | Applied discount code cannot be removed       | Medium   | P3       |
| BUG-PIZZA-002 | Password recovery page fails to load          | High     | P2       |
| BUG-PIZZA-003 | Unauthorized access to customer order details | High     | P1       |

All three defects remain unresolved at the end of Cycle 01.

### Release Readiness

**QA Recommendation: NO-GO for unrestricted production release.**

The quantitative execution and pass rate targets were achieved.

However, unresolved high-severity functional and access control
defects prevent unconditional release approval.

Corrective development, confirmation testing and targeted
regression testing are required.

The project remains suitable for controlled local development
and portfolio demonstration using fictional test data.

For the complete assessment, see the
[Test Summary Report](docs/qa/TEST_SUMMARY_REPORT.md).

## Security & Configuration Management

The project applies several configuration and repository security practices:

- Environment-based credential management
- Exclusion of private configuration files from Git
- Exclusion of local databases and virtual environments
- Django CSRF protection
- Role-based administrative access
- Stripe-hosted payment processing
- Server-side payment verification
- Credential rotation and revocation
- Git history sanitization

These practices support secure development but do not constitute a comprehensive security audit or production security certification.

## Database Design

The application uses a relational SQLite database managed through Django ORM.

The database includes entities for products, categories, users, profiles, reviews, favorites, orders, order items, discount codes, cart snapshots, and contact messages.

The database schema is available in:

- [Database Schema — DBML](pizzashop_schema.dbml)

The DBML file can be imported into [dbdiagram.io](https://dbdiagram.io/) for visualization.

## Known Limitations

- Three unresolved defects were identified during formal QA Cycle 01.
- Order tracking requires improved authorization controls.
- Password recovery requires corrective development.
- Applied discount code removal and replacement require clarification.
- Payment confirmation currently depends on the return flow from Stripe Checkout.
- Production Stripe payments have not been validated.
- Facebook authentication was verified using an authorized QA configuration only.
- SMS notifications are not implemented.
- Each user profile supports one saved delivery address.
- Responsive testing was performed using browser emulation.
- Cross-browser compatibility was not comprehensively verified.
- Automated regression test coverage is planned.
- Comprehensive security, performance and production deployment testing remain outside the completed QA scope.

See [Defect Reports](docs/qa/BUG_REPORTS.md) and
[Test Summary Report](docs/qa/TEST_SUMMARY_REPORT.md)
for additional details.

## Future Improvements

### Corrective Development

- Resolve identified access control vulnerabilities.
- Restore and validate password recovery functionality.
- Improve discount code management.
- Perform confirmation and targeted regression testing.

### Backend Development

- Refactor existing backend functionality for improved maintainability.
- Improve separation of business logic and request handling.
- Develop REST API endpoints using Django REST Framework.
- Introduce API serialization, validation and permission controls.
- Evaluate migration from SQLite to PostgreSQL.
- Improve exception handling and application logging.
- Integrate Stripe webhooks for payment confirmation.
- Strengthen payment verification and idempotency controls.

### Automated Testing

- Implement automated Django unit and integration tests.
- Introduce pytest and pytest-django.
- Implement automated API tests.
- Implement automated end-to-end browser tests.
- Extend requirements and regression test coverage.

### DevOps and Deployment

- Introduce Docker containerization.
- Implement continuous integration with GitHub Actions.
- Expand security and performance testing.
- Validate production deployment configuration.
- Introduce production monitoring and logging.

All items listed above represent planned improvements rather than completed functionality.

## Author

## Marian Nistor

Junior Python Developer | Django | Backend Development | SQL | Git | Software Testing

Engineering professional focused on Python development, Django web applications, relational databases, backend business logic, and software quality assurance.

Open to Junior Python Developer, Junior Django Developer, Junior Backend Developer, and Software Developer opportunities.

- [GitHub](https://github.com/mariannistor81)
- [LinkedIn](https://www.linkedin.com/in/marian-nistor/)

## License

Copyright © 2026 Marian Nistor. All rights reserved.

This project is proprietary software. No rights to use, copy, modify, or distribute the software are granted implicitly.

For licensing terms, please refer to the [LICENSE](LICENSE) file.

## Technical Documentation

For detailed configuration instructions, social authentication,
Stripe integration, email services, and troubleshooting, see:

- [Detailed Setup Guide (Romanian)](docs/SETUP.md)
