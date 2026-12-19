# 🍕 Pizza Shop

Full-Stack Django E-Commerce Application | Python Development & Quality Assurance

![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-6.0-092E20?logo=django)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite)
![Stripe](https://img.shields.io/badge/Payments-Stripe-635BFF?logo=stripe&logoColor=white)
![Git](https://img.shields.io/badge/Version_Control-Git-F05032?logo=git&logoColor=white)
![License](https://img.shields.io/badge/License-Proprietary-red)

## Project Overview

Pizza Shop is a full-stack web application designed to simulate a real-world online food ordering platform.

Developed with Python and Django, the application provides an interactive product catalog, customizable products, user authentication, shopping cart management, discount codes, order tracking, online payment integration, and administrative tools.

The project demonstrates practical skills in software development, database design, third-party service integration, functional testing, regression testing, and secure configuration management.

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

Quality assurance is an important part of the development process. Manual functional testing and technical validation have been performed to verify application behavior, configuration integrity, and regression risks.

### Manual Functional Testing

| Test Scenario                      | Status  |
| ---------------------------------- | ------- |
| Homepage rendering                 | PASS    |
| Product image display              | PASS    |
| Product catalog navigation         | PASS    |
| Category filtering                 | PASS    |
| Product size selection             | PASS    |
| Add product to cart                | PASS    |
| Cart quantity updates              | PASS    |
| Standard user authentication       | PASS    |
| Google OAuth authentication        | PASS    |
| Favorites management               | PASS    |
| Checkout page accessibility        | PASS    |
| Administration panel accessibility | PASS    |
| SMTP email delivery                | PASS    |
| Facebook OAuth authentication      | Pending |
| Stripe end-to-end payment          | Pending |

### Technical Validation

The following commands have been executed successfully:

```bash
python -m pip check
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py migrate --plan
```

Validation results:

- No broken Python dependencies
- No Django system check issues
- No untracked model changes requiring migrations
- No pending database migrations
- Repository and local database integrity verified following Git history maintenance

### Testing Approach

- Manual functional testing
- Regression testing
- Authentication validation
- Configuration validation
- Dependency verification
- Database migration validation
- Repository security verification

Automated test coverage and formal QA documentation are planned improvements.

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

- Stripe webhook integration is not yet implemented.
- Payment confirmation currently depends on the return flow from Stripe Checkout.
- Production Stripe payments have not been validated.
- Facebook authentication requires further functional testing.
- SMS notifications are not implemented.
- Each user profile supports one saved delivery address.
- Automated regression test coverage is planned.

## Future Improvements

- Automated Django unit and integration tests
- End-to-end browser testing
- Formal test plans and test cases
- Structured bug reporting
- Stripe webhook integration
- Continuous integration with GitHub Actions
- Additional security and performance testing
- Production deployment configuration

## Author

Marian Nistor

Python Development | Software Testing | Quality Assurance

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

## Quality Assurance & Software Testing

The project includes structured QA documentation based on a risk-based testing approach.

| Metric | Value |
| --- | --- |
| Documented requirements | 22 |
| Designed manual test cases | 120 |
| Requirement-to-test associations | 167 |
| Requirements design coverage | 100% |
| Critical priority test cases | 28 |
| High priority test cases | 69 |
| Medium priority test cases | 23 |

### QA Documentation

- [Test Plan](docs/qa/TEST_PLAN.md)
- [Manual Test Cases](docs/qa/TEST_CASES.md)
- [Requirements Traceability Matrix](docs/qa/RTM.md)

### Testing Techniques

- Equivalence Partitioning
- Boundary Value Analysis
- Decision Table Testing
- State Transition Testing
- Risk-Based Testing
- Static Testing

Formal test execution and defect reporting are planned as the next QA phase.

Requirements design coverage represents documented traceability, not the test execution pass rate.
