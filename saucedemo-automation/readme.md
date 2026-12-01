# Automated Testing of SauceDemo E-Commerce Application

## Project Overview

This project automates the testing of the SauceDemo E-Commerce web application using Selenium WebDriver, Python, PyTest, and the Page Object Model (POM) design pattern.

### Application Under Test

https://www.saucedemo.com/

The objective of this automation framework is to validate critical functionalities of the SauceDemo application, including:

- User Login
- Invalid Login Validation
- Logout Functionality
- Product Selection
- Add Products to Cart
- Cart Validation
- Remove Products from Cart
- Checkout Process
- Product Sorting
- Reset App State
- Screenshot and Reporting

The framework follows industry-standard automation practices and can be used for regression testing of web applications.

---

# Objectives

The framework is designed to:

- Automate end-to-end user workflows
- Validate application functionality
- Improve test coverage
- Reduce manual testing effort
- Generate execution reports automatically
- Capture screenshots for failed test cases
- Create reusable and maintainable automation scripts

---

# Technologies Used

| Technology | Purpose |
|------------|----------|
| Python | Programming Language |
| Selenium WebDriver | Browser Automation |
| PyTest | Test Framework |
| PyTest HTML | HTML Reporting |
| Page Object Model (POM) | Design Pattern |
| WebDriver Manager | Browser Driver Management |
| Git | Version Control |
| GitHub | Source Code Repository |

---

# Framework Features

✅ Page Object Model (POM)

✅ Explicit Waits

✅ HTML Reporting

✅ Screenshot Capture

✅ Logging Utility

✅ Reusable Components

✅ Random Product Selection

✅ Cart Validation

✅ Checkout Validation

✅ Reset App State Validation

✅ Remove Item Support

✅ Cross-Browser Extendable Structure

---

# Project Structure

```text
saucedemo-automation/
│
├── pages/
│   ├── __init__.py
│   ├── base_page.py
│   ├── login_page.py
│   ├── products_page.py
│   ├── cart_page.py
│   ├── checkout_page.py
│   └── menu_page.py
│
├── tests/
│   ├── __init__.py
│   ├── test_login.py
│   ├── test_invalid_login.py
│   ├── test_logout.py
│   ├── test_cart_visibility.py
│   ├── test_product_selection.py
│   ├── test_add_to_cart.py
│   ├── test_cart_validation.py
│   ├── test_remove_from_cart.py
│   ├── test_remove_all_items.py
│   ├── test_checkout.py
│   ├── test_sorting.py
│   └── test_reset_app_state.py
│
├── utils/
│   ├── __init__.py
│   ├── config_reader.py
│   ├── logger.py
│   ├── random_products.py
│   └── screenshot.py
│
├── reports/
│   ├── logs/
│   ├── screenshots/
│   └── report.html
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Test Scenarios

## TC01 - Valid Login

**Description**

- Login using valid credentials
- Verify successful login

**Expected Result**

- User navigates to Inventory Page

---

## TC02 - Invalid Login

**Description**

- Login using invalid credentials
- Verify error handling

**Expected Result**

- Login should fail
- Error message should appear

---

## TC03 - Logout Functionality

**Description**

- Login successfully
- Logout from application

**Expected Result**

- User is redirected to login page

---

## TC04 - Cart Visibility

**Description**

- Login successfully
- Verify shopping cart icon

**Expected Result**

- Cart icon is visible

---

## TC05 - Product Selection

**Description**

- Select four random products
- Capture product details

**Expected Result**

- Four products are selected successfully

---

## TC06 - Add Products to Cart

**Description**

- Add products to cart
- Verify cart badge count

**Expected Result**

- Cart count should display 4

---

## TC07 - Validate Cart Items

**Description**

- Open cart
- Compare selected products with cart products

**Expected Result**

- Products should match

---

## TC08 - Remove Single Product

**Description**

- Remove one product from cart

**Expected Result**

- Cart count decreases by one

---

## TC09 - Remove All Products

**Description**

- Remove all cart products

**Expected Result**

- Cart becomes empty

---

## TC10 - Checkout Process

**Description**

- Add products
- Complete checkout

**Expected Result**

- Order completes successfully

---

## TC11 - Product Sorting

**Description**

Validate:

- Price Low to High
- Price High to Low
- Product Name A-Z
- Product Name Z-A

**Expected Result**

- Products sorted correctly

---

## TC12 - Reset App State

**Description**

- Add products
- Reset application state

**Expected Result**

- Cart badge disappears
- Application returns to default state

---

# Utilities Implemented

## BasePage

Provides reusable methods:

- click()
- enter_text()
- get_text()
- get_element()
- get_elements()
- wait_for_visibility()
- wait_for_clickable()
- wait_for_text()
- wait_for_url_contains()

---

## Logger Utility

Used for:

- Execution Tracking
- Debugging
- Failure Analysis

Log Location:

```text
reports/logs/
```

---

## Screenshot Utility

Automatically captures screenshots during failures.

Screenshot Location:

```text
reports/screenshots/
```

---

## Random Product Utility

Used to:

- Randomly select products
- Simulate real-user behavior

---

# Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/saucedemo-automation.git
```

Navigate to project directory:

```bash
cd saucedemo-automation
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Requirements

```text
selenium
pytest
pytest-html
webdriver-manager
```

---

# Running Tests

Run entire suite:

```bash
pytest -v
```

Run specific test:

```bash
pytest tests/test_checkout.py -v
```

---

# Generate HTML Report

```bash
pytest -v --html=reports/report.html --self-contained-html
```

---

# Reports

HTML report generated at:

```text
reports/report.html
```

---

# Screenshots

Failure screenshots generated at:

```text
reports/screenshots/
```

---

# Logging

Execution logs generated at:

```text
reports/logs/
```

---

# Best Practices Implemented

- Page Object Model (POM)
- Explicit Waits
- Reusable Functions
- Modular Design
- Screenshot Capture
- Logging
- HTML Reporting
- Maintainable Test Design
- Clean Code Standards

---

# Author

## Developer Details

**Name:** LAVANYA PM

**Course:** Automation Testing Using Selenium Python

**Institution:** GUVI / HCL

**Project:** SauceDemo E-Commerce Automation Framework

**GitHub Repository:**

https://github.com/lavanyadevaa-ui/Project3-E-commerce-Web-App-Automation-Testing

**Email:**

lavanyadevaa@gmail.com

**LinkedIn:**

www.linkedin.com/in/lavanya-pm-975282309

---

# About the Project

This project demonstrates practical implementation of Selenium WebDriver automation using Python, PyTest, and the Page Object Model framework. It covers end-to-end testing of a modern e-commerce application and showcases automation best practices used in real-world software testing projects.

---

# Acknowledgements

- Sauce Labs
- Selenium WebDriver Community
- PyTest Development Team
- Open Source Testing Community
- GUVI
- HCL

---

# License

This project is intended for educational, learning, portfolio, and demonstration purposes.

---

# Conclusion

This automation framework successfully validates the critical business workflows of the SauceDemo e-commerce application, including authentication, product management, cart validation, checkout processing, sorting functionality, and application state management.

The framework is scalable, reusable, maintainable, and suitable for regression testing and automation learning purposes.