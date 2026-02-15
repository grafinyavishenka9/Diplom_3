import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from urls import *
from pages.login_page import LoginPage 
import allure


@pytest.fixture()
def driver_chrome():
    chrome_options = ChromeOptions()
    browser = webdriver.Chrome(options=chrome_options)  
    yield browser
    browser.quit()

@pytest.fixture()
def driver_firefox():
    firefox_options = FirefoxOptions()
    browser = webdriver.Firefox(options=firefox_options) 
    yield browser
    browser.quit()

@pytest.fixture(scope='function')
@allure.step('Авторизация пользователя в Chrome')
def user_login_chrome(driver_chrome):
    login_page = LoginPage(driver_chrome)
    login_page.get_login_page()
    login_page.user_login()
    return driver_chrome

@pytest.fixture(scope='function')
@allure.step('Авторизация пользователя в Firefox')
def user_login_firefox(driver_firefox):
    login_page = LoginPage(driver_firefox)
    login_page.get_login_page()
    login_page.user_login()
    return driver_firefox
