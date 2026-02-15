import allure
from pages.main_page import MainPage
from pages.order_page import OrderPage
from locators.main_page_locators import *
from urls import *
import pytest


class TestOrderPageWithChrome:

    @allure.title('Увеличение счётчиков выполненных заказов при оформлении нового заказа in Chrome')
    @pytest.mark.parametrize('duration', ['total', 'today'])
    def test_when_create_new_order_order_count_increases_in_Chrome(self, user_login_chrome, duration):
        main_page = MainPage(user_login_chrome)
        order_page = OrderPage(user_login_chrome)
        main_page.click_on_element(MainPageLocators.ORDER_BUTTON)
        counter_value_before = order_page.get_number_of_orders_created(duration)
        main_page.get_main_page()
        main_page.drag_ingredient_to_constructor(MainPageLocators.INGREDIENT, MainPageLocators.CONSTRUCTOR_DROP_AREA)
        main_page.click_on_element(MainPageLocators.CREATE_ORDER_BUTTON)
        order_page.get_order_page()
        counter_value_after = order_page.get_number_of_orders_created(duration)
        assert counter_value_after > counter_value_before

    @allure.title('Появление номера заказа в разделе В работе in Chrome')
    def test_order_number_is_in_progress_section_in_Chrome(self, user_login_chrome):
        main_page = MainPage(user_login_chrome)
        order_page = OrderPage(user_login_chrome)
        main_page.click_on_element(MainPageLocators.ORDER_BUTTON)
        counter_value_before = order_page.get_number_of_orders_in_progress()
        main_page.get_main_page()
        main_page.drag_ingredient_to_constructor(MainPageLocators.INGREDIENT, MainPageLocators.CONSTRUCTOR_DROP_AREA)
        main_page.click_on_element(MainPageLocators.CREATE_ORDER_BUTTON)
        order_page.get_order_page()
        counter_value_after = order_page.get_number_of_orders_in_progress()
        assert counter_value_after > counter_value_before

class TestOrderPageWithFirefox:

    @allure.title('Увеличение счётчиков выполненных заказов при оформлении нового заказа in Firefox')
    @pytest.mark.parametrize('duration', ['total', 'today'])
    def test_when_create_new_order_order_count_increases_in_Firefox(self, user_login_firefox, duration):
        main_page = MainPage(user_login_firefox)
        order_page = OrderPage(user_login_firefox)
        main_page.click_on_element(MainPageLocators.ORDER_BUTTON)
        counter_value_before = order_page.get_number_of_orders_created(duration)
        main_page.get_main_page()
        main_page.drag_ingredient_to_constructor_for_firefox(MainPageLocators.INGREDIENT, MainPageLocators.CONSTRUCTOR_DROP_AREA)
        main_page.click_on_element(MainPageLocators.CREATE_ORDER_BUTTON)
        order_page.get_order_page()
        counter_value_after = order_page.get_number_of_orders_created(duration)
        assert counter_value_after > counter_value_before
    
    @allure.title('Появление номера заказа в разделе В работе in Firefox')
    def test_order_number_is_in_progress_section_in_Firefox(self, user_login_firefox):
        main_page = MainPage(user_login_firefox)
        order_page = OrderPage(user_login_firefox)
        main_page.click_on_element(MainPageLocators.ORDER_BUTTON)
        counter_value_before = order_page.get_number_of_orders_in_progress()
        main_page.get_main_page()
        main_page.drag_ingredient_to_constructor_for_firefox(MainPageLocators.INGREDIENT, MainPageLocators.CONSTRUCTOR_DROP_AREA)
        main_page.click_on_element(MainPageLocators.CREATE_ORDER_BUTTON)
        order_page.get_order_page()
        counter_value_after = order_page.get_number_of_orders_in_progress()
        assert counter_value_after > counter_value_before
