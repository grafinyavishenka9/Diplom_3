from selenium.webdriver.common.by import By

class LoginPageLocators:
    LOGIN_EMAIL = (By.XPATH, '//label[text()="Email"]/following-sibling::input')
    LOGIN_PASSWORD = (By.XPATH, '//label[text()="Пароль"]/following-sibling::input')
    LOGIN_BUTTON = (By.XPATH, '//button[text()="Войти"]')
