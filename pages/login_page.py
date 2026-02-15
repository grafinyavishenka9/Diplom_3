import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from locators.login_page_locators import LoginPageLocators
from data import Credentials
from urls import *

class LoginPage(BasePage):

    @allure.step('Открыть страницу авторизации')
    def get_login_page(self):
        self.get_page(LOGIN_PAGE_URL)
        self.wait_for_element_visibility(LoginPageLocators.LOGIN_EMAIL)

    @allure.step('Войти в аккаунт')
    def user_login(self):
        self.enter_data(LoginPageLocators.LOGIN_EMAIL, Credentials.EMAIL)
        self.enter_data(LoginPageLocators.LOGIN_PASSWORD, Credentials.PASSWORD)
        self.click_on_element(LoginPageLocators.LOGIN_BUTTON)
        self.wait_for_element_visibility(MainPageLocators.INGREDIENT)
        