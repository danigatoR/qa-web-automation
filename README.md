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

<pre>
qa-web-automation/
│
├── pages/                 # Page Objects
├── tests/                 # Test cases
├── screenshots/           # Failure screenshots
│
├── conftest.py            # Pytest fixtures
├── pytest.ini             # Pytest configuration
├── requirements.txt       # Project dependencies
├── .gitignore
└── README.md
</pre>

### Main directories

- **pages/** — Page Object classes containing selectors, getters and actions for each application page.
- **tests/** — Automated test scenarios covering positive and negative behaviours.
- **screenshots/** — Screenshots captured when tests fail. This directory is excluded from version control.