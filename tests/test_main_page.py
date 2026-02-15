import allure
from pages.main_page import MainPage
from locators.main_page_locators import *
from urls import *


class TestMainPageWithChrome:

    @allure.title('Тест нажатия кнопки "Лента заказов" в Chrome')
    def test_click_order_button_in_chrome(self,driver_chrome):
        main_page = MainPage(driver_chrome)
        main_page.get_main_page()
        main_page.click_on_element(MainPageLocators.ORDER_BUTTON)
        assert main_page.get_page_url() == ORDER_PAGE_URL    

    @allure.title('Тест нажатия кнопки "Конструктор" в Chrome')
    def test_click_constructor_button_in_chrome(self,driver_chrome):
        main_page = MainPage(driver_chrome)
        main_page.get_main_page()
        main_page.click_on_element(MainPageLocators.ORDER_BUTTON)
        main_page.click_on_element(MainPageLocators.CONSTRUCTOR_BUTTON)
        assert main_page.get_page_url() == MAIN_PAGE_URL   

    @allure.title('Тест открытия всплывающего окна в Chrome')
    def test_click_on_ingredient_window_open_and_is_visible_in_chrome(self,driver_chrome):
        main_page = MainPage(driver_chrome)
        main_page.get_main_page()
        main_page.click_on_element(MainPageLocators.INGREDIENT)
        assert main_page.is_element_present(MainPageLocators.INGREDIENT_WINDOW) == True    

    @allure.title('Тест закрытия всплывающего окна ингредиента в Chrome')
    def test_click_on_ingredient_window_close_and_is_not_visible_in_chrome(self,driver_chrome):
        main_page = MainPage(driver_chrome)
        main_page.get_main_page()
        main_page.click_on_element(MainPageLocators.INGREDIENT)
        if main_page.is_element_present(MainPageLocators.INGREDIENT_WINDOW):
            main_page.click_on_element(MainPageLocators.INGRIDIENT_WINDOW_CLOSE_BUTTON)
        assert main_page.is_element_not_present(MainPageLocators.INGREDIENT_WINDOW) == True 

    @allure.title("Увеличение счетчика ингредиента в Chrome")
    def test_ingredient_counter_increases_in_chrome(self, driver_chrome):
        main_page = MainPage(driver_chrome)
        main_page.get_main_page()
        counter_value_before = main_page.get_counter_value(MainPageLocators.INGREDIENT_COUNTER)
        main_page.drag_ingredient_to_constructor(MainPageLocators.INGREDIENT, MainPageLocators.CONSTRUCTOR_DROP_AREA)
        counter_value_after = main_page.get_counter_value(MainPageLocators.INGREDIENT_COUNTER)
        assert counter_value_after > counter_value_before    

class TestMainPageWithFirefox:

    @allure.title('Тест нажатия кнопки "Лента заказов" в Firefox')
    def test_click_order_button_in_firefox(self,driver_firefox):
        main_page = MainPage(driver_firefox)
        main_page.get_main_page()
        main_page.click_on_element(MainPageLocators.ORDER_BUTTON)
        assert main_page.get_page_url() == ORDER_PAGE_URL

    @allure.title('Тест нажатия кнопки "Конструктор" в Firefox')
    def test_click_constructor_button_in_firefox(self,driver_firefox):
        main_page = MainPage(driver_firefox)
        main_page.get_main_page()
        main_page.click_on_element(MainPageLocators.ORDER_BUTTON)
        main_page.click_on_element(MainPageLocators.CONSTRUCTOR_BUTTON)
        assert main_page.get_page_url() == MAIN_PAGE_URL

    @allure.title('Тест открытия всплывающего окна в Firefox')
    def test_click_on_ingredient_window_open_and_is_visible_in_firefox(self,driver_firefox):
        main_page = MainPage(driver_firefox)
        main_page.get_main_page()
        main_page.click_on_element(MainPageLocators.INGREDIENT)
        assert main_page.is_element_present(MainPageLocators.INGREDIENT_WINDOW) == True

    @allure.title('Тест закрытия всплывающего окна в Firefox')
    def test_click_on_ingredient_window_close_and_is_not_visible_in_firefox(self,driver_firefox):
        main_page = MainPage(driver_firefox)
        main_page.get_main_page()
        main_page.click_on_element(MainPageLocators.INGREDIENT)
        if main_page.is_element_present(MainPageLocators.INGREDIENT_WINDOW):
            main_page.click_on_element(MainPageLocators.INGRIDIENT_WINDOW_CLOSE_BUTTON)
        assert main_page.is_element_not_present(MainPageLocators.INGREDIENT_WINDOW) == True

    @allure.title("Увеличение счетчика ингредиента в Firefox")
    def test_ingredient_counter_increases_in_firefox(self, driver_firefox):
        main_page = MainPage(driver_firefox)
        main_page.get_main_page()     
        counter_value_before = main_page.get_counter_value(MainPageLocators.INGREDIENT_COUNTER)
        main_page.drag_ingredient_to_constructor_for_firefox(MainPageLocators.INGREDIENT, MainPageLocators.CONSTRUCTOR_DROP_AREA)
        counter_value_after = main_page.get_counter_value(MainPageLocators.INGREDIENT_COUNTER)
        assert counter_value_after > counter_value_before
