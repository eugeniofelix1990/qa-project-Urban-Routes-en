import data
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


# do not modify
def retrieve_phone_code(driver) -> str:
    """This code returns a phone confirmation code as a string.
    Use it when the application expects the confirmation code to pass it to your tests.
    The phone confirmation code can only be retrieved after requesting it in the application."""

    import json
    import time
    from selenium.common import WebDriverException
    code = None
    for i in range(10):
        try:
            logs = [log["message"] for log in driver.get_log('performance') if log.get("message")
                    and 'api/v1/number?number' in log.get("message")]
            for log in reversed(logs):
                message_data = json.loads(log)["message"]
                body = driver.execute_cdp_cmd('Network.getResponseBody',
                                              {'requestId': message_data["params"]["requestId"]})
                code = ''.join([x for x in body['body'] if x.isdigit()])
        except WebDriverException:
            time.sleep(1)
            continue
        if not code:
            raise Exception("Phone confirmation code was not found.\n"
                            "Use 'retrieve_phone_code' only after requesting the code in your application.")
        return code


class UrbanRoutesPage:
    # Step 1: Route
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')

    # Step 2: Comfort tariff
    request_taxi_button = (By.CSS_SELECTOR, "button.button.round")
    comfort_tariff_card = (
        By.XPATH,
        "//div[contains(@class, 'tcard')][.//div[contains(@class, 'tcard-title') and text()='Comfort']]"
    )
    active_tariff_card = (By.CSS_SELECTOR, "div.tariff-cards div.tcard.active")

    # Step 3: Phone number and SMS code
    phone_number_button = (By.CLASS_NAME, 'np-button')
    phone_input = (By.ID, 'phone')
    next_phone_button = (By.CSS_SELECTOR, "div.section.active button[type='submit']")
    sms_code_input = (By.ID, 'code')
    confirm_code_button = (By.XPATH, "//div[contains(@class, 'section active')]//button[@type='submit']")
    confirmed_phone_text = (By.CSS_SELECTOR, "div.np-button div.np-text")

    # Step 4: Credit card
    payment_method_button = (By.CSS_SELECTOR, "div.pp-button.filled")
    add_card_row = (
        By.XPATH,
        "//div[contains(@class, 'pp-row')][.//div[contains(@class, 'pp-title') and (text()='Add a card' or text()='Agregar tarjeta')]]"
    )
    card_number_input = (By.NAME, 'number')
    card_code_input = (By.CSS_SELECTOR, "input#code.card-input")
    add_card_submit_button = (By.CSS_SELECTOR, "div.pp-buttons button[type='submit']")
    close_payment_modal_button = (
        By.CSS_SELECTOR,
        "div.payment-picker.open div.section.active button.close-button.section-close"
    )
    payment_method_value = (By.CLASS_NAME, 'pp-value-text')

    # Step 5: Comment for the driver
    driver_comment_input = (By.ID, 'comment')

    # Step 6: Blanket and handkerchiefs
    blanket_and_handkerchiefs_switch = (
        By.CSS_SELECTOR,
        "div.reqs-body div.r-type-switch div.switch span.slider"
    )
    blanket_and_handkerchiefs_checkbox = (
        By.CSS_SELECTOR,
        "div.reqs-body div.r-type-switch div.switch input[type='checkbox']"
    )

    # Step 7: Ice cream
    ice_cream_plus_button = (
        By.CSS_SELECTOR,
        "div.reqs-body div.r-type-counter div.counter-plus"
    )
    ice_cream_counter_value = (
        By.CSS_SELECTOR,
        "div.reqs-body div.r-type-counter div.counter-value"
    )

    # Step 8: Order / Car search modal
    book_taxi_button = (By.CSS_SELECTOR, "div.smart-button-wrapper button.smart-button")
    order_modal = (By.CSS_SELECTOR, "div.order.shown div.order-body")
    order_header_title = (By.CSS_SELECTOR, "div.order.shown div.order-header-title")

    # Step 9: Driver information
    driver_rating = (By.CSS_SELECTOR, "div.order.shown div.order-btn-rating")
    driver_name = (
        By.CSS_SELECTOR,
        "div.order.shown div.order-subbody div.order-buttons div.order-btn-group > div:nth-of-type(2)"
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)
        self.driver_wait = WebDriverWait(driver, 60)

    def wait_for_element(self, locator):
        return self.wait.until(expected_conditions.visibility_of_element_located(locator))

    def wait_for_clickable_element(self, locator):
        return self.wait.until(expected_conditions.element_to_be_clickable(locator))

    def wait_for_present_element(self, locator):
        return self.wait.until(expected_conditions.presence_of_element_located(locator))

    # --- Step 1 ---
    def set_from(self, from_address):
        from_input = self.wait_for_element(self.from_field)
        from_input.clear()
        from_input.send_keys(from_address)

    def set_to(self, to_address):
        to_input = self.wait_for_element(self.to_field)
        to_input.clear()
        to_input.send_keys(to_address)

    def get_from(self):
        return self.wait_for_element(self.from_field).get_property('value')

    def get_to(self):
        return self.wait_for_element(self.to_field).get_property('value')

    def set_route(self, from_address, to_address):
        self.set_from(from_address)
        self.set_to(to_address)

    # --- Step 2 ---
    def click_request_taxi(self):
        taxi_button = self.wait_for_clickable_element(self.request_taxi_button)
        taxi_button.click()

    def select_comfort_rate(self):
        comfort_card = self.wait_for_clickable_element(self.comfort_tariff_card)
        comfort_card.click()

    def get_active_tariff_text(self):
        active_card = self.wait_for_element(self.active_tariff_card)
        return active_card.text

    # --- Step 3 ---
    def open_phone_modal(self):
        phone_btn = self.wait_for_clickable_element(self.phone_number_button)
        phone_btn.click()

    def enter_phone_number(self, phone_number):
        phone_field = self.wait_for_element(self.phone_input)
        phone_field.clear()
        phone_field.send_keys(phone_number)

    def submit_phone_number(self):
        next_btn = self.wait_for_clickable_element(self.next_phone_button)
        next_btn.click()

    def enter_sms_code(self, code):
        code_field = self.wait_for_element(self.sms_code_input)
        code_field.clear()
        code_field.send_keys(code)

    def confirm_sms_code(self):
        confirm_btn = self.wait_for_clickable_element(self.confirm_code_button)
        confirm_btn.click()

    def set_phone_number(self, phone_number):
        self.open_phone_modal()
        self.enter_phone_number(phone_number)
        self.submit_phone_number()
        code = retrieve_phone_code(self.driver)
        self.enter_sms_code(code)
        self.confirm_sms_code()

    def get_confirmed_phone_text(self):
        return self.wait_for_element(self.confirmed_phone_text).text

    # --- Step 4 ---
    def open_payment_method_modal(self):
        payment_btn = self.wait_for_clickable_element(self.payment_method_button)
        payment_btn.click()

    def click_add_card_option(self):
        add_card = self.wait_for_clickable_element(self.add_card_row)
        add_card.click()

    def enter_card_number(self, card_number):
        number_field = self.wait_for_element(self.card_number_input)
        number_field.clear()
        number_field.send_keys(card_number)

    def enter_card_code(self, card_code):
        code_field = self.wait_for_element(self.card_code_input)
        code_field.clear()
        code_field.send_keys(card_code)
        code_field.send_keys(Keys.TAB)

    def submit_card_details(self):
        add_btn = self.wait_for_clickable_element(self.add_card_submit_button)
        add_btn.click()

    def close_payment_modal(self):
        close_btn = self.wait_for_clickable_element(self.close_payment_modal_button)
        close_btn.click()

    def add_credit_card(self, card_number, card_code):
        self.open_payment_method_modal()
        self.click_add_card_option()
        self.enter_card_number(card_number)
        self.enter_card_code(card_code)
        self.submit_card_details()
        self.close_payment_modal()

    def get_payment_method_text(self):
        return self.wait_for_element(self.payment_method_value).text

    # --- Step 5 ---
    def set_driver_comment(self, message):
        comment_field = self.wait_for_element(self.driver_comment_input)
        comment_field.clear()
        comment_field.send_keys(message)

    def get_driver_comment(self):
        return self.wait_for_element(self.driver_comment_input).get_property('value')

    # --- Step 6 ---
    def select_blanket_and_handkerchiefs(self):
        switch_element = self.wait_for_clickable_element(self.blanket_and_handkerchiefs_switch)
        switch_element.click()

    def is_blanket_and_handkerchiefs_selected(self):
        checkbox = self.wait_for_present_element(self.blanket_and_handkerchiefs_checkbox)
        return checkbox.is_selected()

    # --- Step 7 ---
    def add_ice_cream(self, quantity=2):
        for expected_count in range(1, quantity + 1):
            plus_button = self.wait_for_clickable_element(self.ice_cream_plus_button)
            plus_button.click()
            self.wait.until(
                lambda d: d.find_element(*self.ice_cream_counter_value).text.strip() == str(expected_count)
            )

    def get_ice_cream_count(self):
        return int(self.wait_for_element(self.ice_cream_counter_value).text)

    # --- Step 8 ---
    def click_book_taxi(self):
        book_btn = self.wait_for_clickable_element(self.book_taxi_button)
        book_btn.click()

    def is_order_modal_displayed(self):
        return self.wait_for_element(self.order_modal).is_displayed()

    def get_order_header_title(self):
        return self.wait_for_element(self.order_header_title).text.strip()

    # --- Step 9 ---
    def wait_for_driver_info(self):
        return self.driver_wait.until(
            expected_conditions.visibility_of_element_located(self.driver_rating)
        )

    def get_driver_rating(self):
        return self.wait_for_driver_info().text.strip()

    def get_driver_name(self):
        self.wait_for_driver_info()
        return self.driver_wait.until(
            expected_conditions.visibility_of_element_located(self.driver_name)
        ).text.strip()


class TestUrbanRoutes:

    driver = None

    @classmethod
    def setup_class(cls):
        options = webdriver.ChromeOptions()
        options.set_capability("goog:loggingPrefs", {"performance": "ALL"})
        cls.driver = webdriver.Chrome(options=options)

    def test_set_route(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.set_route(data.address_from, data.address_to)
        assert routes_page.get_from() == data.address_from
        assert routes_page.get_to() == data.address_to

    def test_select_comfort_rate(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.click_request_taxi()
        routes_page.select_comfort_rate()
        assert "Comfort" in routes_page.get_active_tariff_text()

    def test_set_phone_number(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.set_phone_number(data.phone_number)
        assert data.phone_number in routes_page.get_confirmed_phone_text()

    def test_add_credit_card(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.add_credit_card(data.card_number, data.card_code)
        assert routes_page.get_payment_method_text() in ("Card", "Tarjeta")

    def test_write_driver_comment(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.set_driver_comment(data.message_for_driver)
        assert routes_page.get_driver_comment() == data.message_for_driver

    def test_order_blanket_and_handkerchiefs(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.select_blanket_and_handkerchiefs()
        assert routes_page.is_blanket_and_handkerchiefs_selected()

    def test_order_two_ice_creams(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.add_ice_cream(2)
        assert routes_page.get_ice_cream_count() == 2

    def test_car_search_modal_appears(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.click_book_taxi()
        assert routes_page.is_order_modal_displayed()
        assert routes_page.get_order_header_title() in (
            "Car search",
            "Buscar automóvil",
            "Buscando automóvil",
        )

    def test_driver_info_appears(self):
        routes_page = UrbanRoutesPage(self.driver)
        rating_text = routes_page.get_driver_rating()
        driver_name_text = routes_page.get_driver_name()
        assert len(driver_name_text) > 0
        float(rating_text.replace(",", "."))

    @classmethod
    def teardown_class(cls):
        if cls.driver:
            cls.driver.quit()
