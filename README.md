# Urban Routes - End-to-End QA Automation

Automated end-to-end test suite for the **Urban Routes** web application, built with **Python**, **Pytest**, **Selenium WebDriver**, and the **Page Object Model (POM)** design pattern.

## Overview

This project automates a 9-step user journey across the Urban Routes ride-hailing flow:

1. Setting origin and destination addresses (`test_set_route`).
2. Selecting the **Comfort** tariff (`test_select_comfort_rate`).
3. Entering a phone number, retrieving the SMS confirmation code via Chrome performance logs and CDP (`retrieve_phone_code`), and confirming it (`test_set_phone_number`).
4. Adding a credit card and verifying the selected payment method (`test_add_credit_card`).
5. Writing a comment for the driver (`test_write_driver_comment`).
6. Toggling the blanket and handkerchiefs option (`test_order_blanket_and_handkerchiefs`).
7. Adding two ice creams and verifying the counter (`test_order_two_ice_creams`).
8. Booking the taxi and verifying that the car-search modal appears (`test_car_search_modal_appears`).
9. Waiting for the modal state change and validating the assigned driver's name and rating (`test_driver_info_appears`).

## Technologies and Techniques

* **Python 3** and **Pytest** for test execution and assertions.
* **Selenium WebDriver** for browser automation.
* **Page Object Model (POM)**: locators and page interactions (`UrbanRoutesPage`) are separated from test cases (`TestUrbanRoutes`).
* **Explicit waits** (`WebDriverWait` + `expected_conditions`) synchronized with element visibility, clickability and modal state changes.
* **Chrome performance logs and CDP** (`Network.getResponseBody`) to capture the SMS verification code.
* **Centralized test data** in `data.py`.

## Setup and Execution

### 1. Clone the repository

    git clone <repository-url>
    cd qa-project-Urban-Routes-es

### 2. Create a virtual environment and install dependencies

    python3 -m venv .venv
    source .venv/bin/activate
    pip install pytest selenium

### 3. Configure the server URL

Update `urban_routes_url` in `data.py` with an active server URL (including `?lng=es`) before running the suite.

### 4. Run the tests

    pytest main.py -v
