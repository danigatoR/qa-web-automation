# QA Web Automation — SauceDemo

Automated web testing project built with Python, Playwright and Pytest.

This project automates key user flows of the SauceDemo demo e-commerce application, including authentication, product management, shopping cart interactions and the complete checkout process.

The project follows the Page Object Model (POM) pattern to separate page interactions from test logic and improve maintainability.

---

## Project Overview

The goal of this project is to build a maintainable automated test suite for a web-based e-commerce application.

The application was first explored manually to identify:

- Main user flows
- Interactive elements
- Testable behaviours
- Relevant `data-test` attributes
- Positive and negative scenarios

Based on this exploration, the automated tests were designed around the most relevant user journeys and application behaviours.

---

## Tech Stack

- **Python**
- **Playwright**
- **Pytest**
- **Page Object Model (POM)**

---

## Project Structure

qa-web-automation/
│
├── pages/
│   ├── base_page.py
│   ├── login_page.py
│   ├── products_page.py
│   ├── cart_page.py
│   ├── checkout_step_one_page.py
│   ├── checkout_step_two_page.py
│   └── checkout_complete_page.py
│
├── tests/
│   ├── test_login.py
│   ├── test_invalid_login.py
│   ├── test_add_to_cart.py
│   ├── test_remove_backpack.py
│   ├── test_checkout_required_first_name.py
│   ├── test_complete_purchase.py
│   └── test_generate_pdf.py
│
├── screenshots/
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md