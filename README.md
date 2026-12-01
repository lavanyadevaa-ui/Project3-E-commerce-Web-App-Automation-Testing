# Automated Testing of E-Commerce Web Application

## Project Overview

This project automates the testing of the SauceDemo E-Commerce web application using Selenium WebDriver, Python, PyTest, and the Page Object Model (POM) design pattern.

### Application Under Test

🔗 https://www.saucedemo.com/

The primary objective of this project is to validate critical functionalities of the application, including:

- User Authentication
- Product Browsing
- Product Selection
- Cart Management
- Checkout Process
- Product Sorting
- Reset App State Functionality
- Order Confirmation Validation

The framework is designed to provide reliable regression testing through structured, reusable, and maintainable automation scripts.

---

# Objectives

The automation framework aims to:

- Automate end-to-end user workflows.
- Validate functional and UI behavior.
- Verify product data accuracy.
- Simulate real user interactions.
- Generate execution reports automatically.
- Improve test coverage and reduce manual effort.

---

# Scope

The automation framework covers:

- Login validation using valid and invalid credentials
- Logout functionality
- Product catalog validation
- Product selection and data extraction
- Cart functionality validation
- Cart item verification
- Complete checkout workflow
- Product sorting validation
- Reset application state validation
- Screenshot capture and reporting

---

# Technologies Used

| Technology | Purpose |
|------------|----------|
| Python | Programming Language |
| Selenium WebDriver | Browser Automation |
| PyTest | Test Framework |
| PyTest HTML | Test Reporting |
| Page Object Model (POM) | Design Pattern |
| WebDriver Manager | Browser Driver Management |
| Git | Version Control |
| GitHub | Source Code Repository |

---

# Framework Design Pattern

This project follows:

- Page Object Model (POM)
- Data-Driven Testing
- Keyword-Driven Testing Concepts
- Explicit Wait Strategy
- Reusable Utility Components
- Modular Test Design
- HTML Reporting

---

# Project Structure

```text
saucedemo-automation/
│
├── tests/
│   ├── test_login.py
│   ├── test_logout.py
│   ├── test_cart_visibility.py
│   ├── test_product_selection.py
│   ├── test_add_to_cart.py
│   ├── test_cart_validation.py
│   ├── test_checkout.py
│   ├── test_sorting.py
│   └── test_reset_app_state.py
│
├── pages/
│   ├── login_page.py
│   ├── products_page.py
│   ├── cart_page.py
│   ├── checkout_page.py
│   └── menu_page.py
│
├── utils/
│   ├── config_reader.py
│   ├── random_products.py
│   ├── logger.py
│   └── screenshot.py
│
├── test_data/
│   ├── valid_users.json
│   └── invalid_users.json
│
├── reports/
│   ├── report.html
│   └── screenshots/
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Test Scenarios

## Test Case 1 – Login with Valid Users

### Scenario
Login with various predefined users.

### Description
- Login with different predefined usernames.
- Verify successful authentication.
- Validate landing page.

### Expected Result
- User successfully accesses the application.
- Products page is displayed.

---

## Test Case 2 – Login with Invalid Credentials

### Scenario
Validate login functionality using invalid credentials.

### Description
- Enter invalid username and password.
- Attempt login.

### Expected Result
- Error message should be displayed.
- Access should be denied.

---

## Test Case 3 – Validate Logout Functionality

### Scenario
Verify logout functionality.

### Description
- Login successfully.
- Open menu.
- Click Logout.

### Expected Result
- User is redirected to the login page.

---

## Test Case 4 – Validate Cart Icon Visibility

### Scenario
Verify the visibility of cart icon.

### Description
- Login to application.
- Verify cart icon is displayed.

### Expected Result
- Cart icon should always be accessible after login.

---

## Test Case 5 – Random Product Selection and Data Extraction

### Scenario
Randomly select products and capture details.

### Description
- Randomly select 4 products from available products.
- Retrieve product names.
- Retrieve product prices.

### Expected Result
- Product details should be captured correctly.

---

## Test Case 6 – Add Products to Cart

### Scenario
Add selected products to cart.

### Description
- Add four randomly selected products.
- Validate cart count.

### Expected Result
- Cart badge should display count = 4.
- Products should be listed in the cart.

---

## Test Case 7 – Validate Cart Details

### Scenario
Verify cart contents.

### Description
- Navigate to cart page.
- Compare product details with selected products.

### Expected Result
- Product names and prices should match the selected products.

---

## Test Case 8 – Complete Checkout Process

### Scenario
Validate checkout flow.

### Description
- Proceed to checkout.
- Enter customer information.
- Capture screenshot of order summary.
- Finish checkout process.

### Expected Result
- Checkout completes successfully.
- Confirmation message is displayed.
- Order summary contains correct product information.

---

## Test Case 9 – Validate Product Sorting

### Scenario
Verify sorting functionality.

### Description
Validate sorting options:

- Name (A → Z)
- Name (Z → A)
- Price (Low → High)
- Price (High → Low)

### Expected Result
- Products should be displayed according to selected sorting criteria.
- Order summary should reflect sorted behavior.

---

## Test Case 10 – Validate Reset App State

### Scenario
Verify "Reset App State" functionality.

### Description
- Add products to cart.
- Navigate through application.
- Open menu.
- Click Reset App State.

### Expected Result
- Cart should be cleared.
- Application returns to default state.
- No products remain selected.

---

# Test Data

## Valid Users

```text
standard_user
locked_out_user
problem_user
performance_glitch_user
error_user
visual_user
```

## Password

```text
secret_sauce
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/saucedemo-automation.git
```

## Navigate to Project Directory

```bash
cd saucedemo-automation
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Execute Tests

## Run Complete Test Suite

```bash
pytest -v
```

## Generate HTML Report

```bash
pytest --html=reports/report.html --self-contained-html
```

## Run Specific Test

```bash
pytest tests/test_checkout.py -v
```

---

# requirements.txt

```text
selenium
pytest
pytest-html
webdriver-manager
```

---

# Reporting

The framework automatically generates:

- HTML Execution Reports
- Screenshots
- Console Logs
- Test Execution Summary

### Report Location

```text
reports/report.html
```

### Screenshots Location

```text
reports/screenshots/
```

---

# Best Practices Implemented

✅ Page Object Model (POM)

✅ Explicit Waits

✅ Data-Driven Testing

✅ Reusable Functions

✅ Error Handling

✅ Random Product Selection

✅ Screenshot Capture

✅ HTML Reporting

✅ Clean Coding Principles

✅ Modular Framework Design

✅ Git Version Control

---

# Expected Deliverables

- Selenium Automation Framework
- Automated Test Cases
- Page Object Model Structure
- Test Execution Reports
- Screenshots
- Logs
- GitHub Repository
- Complete Documentation

---

# Author

This project was developed as part of the Automation Testing using Selenium Python program to demonstrate end-to-end web automation testing using Selenium WebDriver, PyTest, and the Page Object Model (POM) framework.

## Author Details

**Name:** Lavanya PM

**Course:** Automation Testing using Selenium Python

**Institution:** GUVI / HCL

**Project:** Automated Testing of E-Commerce Web Application (SauceDemo)

**GitHub Repository:**  
https://github.com/lavanyadevaa-ui/Project3-E-commerce-Web-App-Automation-Testing/

**Email:**  
lavanyadevaa@gmail.com

**LinkedIn:**  
www.linkedin.com/in/lavanya-pm-975282309

---

## About the Author

An aspiring Automation Test Engineer with hands-on experience in Selenium WebDriver, Python, PyTest, Page Object Model (POM), HTML Reporting, and Test Automation Framework Development.

This project demonstrates practical implementation of:

- Selenium WebDriver Automation
- PyTest Framework
- Page Object Model Design Pattern
- End-to-End Test Scenarios
- Automated Reporting
- Framework Development Best Practices

The framework is built to simulate real-world automation testing activities and follows industry-standard software testing practices.

---

# Acknowledgements

- Sauce Labs for providing the SauceDemo platform.
- Selenium WebDriver Community.
- PyTest Development Team.
- Open Source Testing Community.
- GUVI and HCL for project guidance and learning support.

---

# License

This project is created for educational, learning, portfolio, and demonstration purposes only.

---

# Conclusion

This project successfully automates the end-to-end functionality of the SauceDemo E-Commerce application using Selenium WebDriver, Python, PyTest, and the Page Object Model (POM) framework.

The automation suite validates:

- User Authentication
- Product Selection
- Cart Operations
- Checkout Processing
- Product Sorting
- Reset Application State

The framework is scalable, maintainable, reusable, and suitable for regression testing in real-world web applications. By leveraging automation best practices, it ensures software quality, repeatability, faster execution, and reliable test coverage for critical business workflows.
