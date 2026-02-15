from selenium.webdriver.common.by import By

class RegistrationPageLocators:

    REGISTRATION_NAME = (By.XPATH, '//label[text()="Имя"]/following-sibling::input')
    REGISTRATION_EMAIL = (By.XPATH, '//label[text()="Email"]/following-sibling::input')
    REGISTRATION_PASSWORD = (By.XPATH, '//label[text()="Пароль"]/following-sibling::input')
    REGISTRATION_BUTTON = (By.XPATH, '//button[text()="Зарегистрироваться"]')
    REGISTRATION_VERIFY = (By.XPATH,'//button[text()="Войти"]')
