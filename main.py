from selenium import webdriver

import data
from pages import UrbanRoutesPage


class TestUrbanRoutes:

    driver = None

    @classmethod
    def setup_class(cls):
        options = webdriver.ChromeOptions()
        options.set_capability("goog:loggingPrefs", {"performance": "ALL"})
        cls.driver = webdriver.Chrome(options=options)
        cls.driver.get(data.urban_routes_url)

    def test_set_route(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.set_route(data.address_from, data.address_to)
        assert routes_page.get_from() == data.address_from
        assert routes_page.get_to() == data.address_to

    def test_select_comfort_rate(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.click_request_taxi()
        routes_page.select_comfort_rate()
        assert routes_page.get_active_tariff_text() == "Comfort"

    def test_set_phone_number(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.set_phone_number(data.phone_number)
        assert routes_page.get_confirmed_phone_text() == data.phone_number

    def test_add_credit_card(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.add_credit_card(data.card_number, data.card_code)
        assert routes_page.get_payment_method_text() == "Card"

    def test_write_driver_comment(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.set_driver_comment(data.message_for_driver)
        assert routes_page.get_driver_comment() == data.message_for_driver

    def test_order_blanket_and_handkerchiefs(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.select_blanket_and_handkerchiefs()
        assert routes_page.is_blanket_and_handkerchiefs_selected() is True

    def test_order_two_ice_creams(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.add_ice_cream(2)
        assert routes_page.get_ice_cream_count() == 2

    def test_car_search_modal_appears(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.click_book_taxi()
        assert routes_page.is_order_modal_displayed()
        assert routes_page.get_order_header_title() == "Car search"

    def test_driver_info_appears(self):
        routes_page = UrbanRoutesPage(self.driver)
        rating_text = routes_page.get_driver_rating()
        driver_name_text = routes_page.get_driver_name()
        order_title = routes_page.get_order_header_title()
        rating_value = float(rating_text.replace(",", "."))

        assert order_title.startswith("The driver will arrive in")
        assert len(driver_name_text) > 0
        assert any(char.isalpha() for char in driver_name_text)
        assert 0.0 <= rating_value <= 5.0

    @classmethod
    def teardown_class(cls):
        if cls.driver:
            cls.driver.quit()
