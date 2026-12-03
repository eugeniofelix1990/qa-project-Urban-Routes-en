# Urban Routes - End-to-End QA Automation

Automated end-to-end test suite for the **Urban Routes** web application, built with **Python**, **Pytest**, **Selenium WebDriver**, and the **Page Object Model (POM)** design pattern.

## Project Overview

This project automates a 9-step user flow for booking a ride on **Urban Routes**, separating test data, helper utilities, page interactions, and test assertions into dedicated modules:

1. Set origin and destination addresses (`test_set_route`).
2. Open the ride request flow and select the **Comfort** tariff (`test_select_comfort_rate`).
3. Enter the phone number, retrieve the SMS verification code via Chrome performance logs and CDP (`retrieve_phone_code`), and confirm it (`test_set_phone_number`).
4. Open the payment modal, add a credit card, and verify the selected payment method (`test_add_credit_card`).
5. Enter a comment for the driver (`test_write_driver_comment`).
6. Toggle the blanket and handkerchiefs option (`test_order_blanket_and_handkerchiefs`).
7. Add two ice creams and verify the counter value (`test_order_two_ice_creams`).
8. Book the taxi and verify that the car-search modal and header appear (`test_car_search_modal_appears`).
9. Wait for driver assignment and validate the assigned driver's rating and name (`test_driver_info_appears`).

## Technologies and Techniques

* **Python 3** and **Pytest** for test execution, lifecycle hooks (`setup_class` / `teardown_class`), and assertions.
* **Selenium WebDriver** for browser automation across multiple locator strategies (`By.ID`, `By.NAME`, `By.CLASS_NAME`, `By.CSS_SELECTOR`, and `By.XPATH`).
* **Page Object Model (POM)**: encapsulates locators, explicit waits, and UI actions inside `UrbanRoutesPage` (`pages.py`), keeping test scenarios and assertions inside `TestUrbanRoutes` (`main.py`).
* **Explicit Waits**: `WebDriverWait` paired with `expected_conditions` (visibility, clickability, presence, and state conditions) for asynchronous UI transitions and driver assignment.
* **Chrome Performance Logs and CDP**: `Network.getResponseBody` inside `retrieve_phone_code` (`helpers.py`) to extract the SMS confirmation code.
* **Environment and Repository Hygiene**: isolated virtual environment (`.venv`), dependencies listed in `requirements.txt`, and ignored artifacts in `.gitignore`.

## Project Architecture

    qa-project-Urban-Routes-es/
    ├── .gitignore        # Ignores .venv/, __pycache__/, .pytest_cache/
    ├── requirements.txt  # Project dependencies
    ├── README.md         # Documentation and run instructions
    ├── data.py           # Test data (URL, addresses, phone, card, driver comment)
    ├── helpers.py        # Helper functions, including retrieve_phone_code()
    ├── pages.py          # UrbanRoutesPage: locators, explicit waits, Selenium actions
    └── main.py           # TestUrbanRoutes: setup/teardown, tests, and assertions

### Module Responsibilities

* `data.py`: centralized test data (`urban_routes_url`, `address_from`, `address_to`, `phone_number`, `card_number`, `card_code`, `message_for_driver`).
* `helpers.py`: utility functions, specifically `retrieve_phone_code(driver)`.
* `pages.py`: `UrbanRoutesPage`, element locators, `WebDriverWait` helpers, and interaction methods (click, send_keys, getters, state checks).
* `main.py`: `TestUrbanRoutes`, Chrome WebDriver setup and teardown, calls to `UrbanRoutesPage` methods, and validation with `assert`.

## Setup and Execution

### 1. Clone the repository

    git clone https://github.com/eugeniofelix1990/qa-project-Urban-Routes-es.git
    cd qa-project-Urban-Routes-es

### 2. Create a virtual environment and install dependencies

    python3 -m venv .venv
    source .venv/bin/activate
    pip install --upgrade pip
    pip install -r requirements.txt

### 3. Configure the server URL

Update `urban_routes_url` in `data.py` with an active container URL before running the tests.

### 4. Run the tests

    pytest main.py -v
