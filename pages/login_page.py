# pages/login_page.py

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    """
    Page Object для страницы логина на https://practicetestautomation.com/practice-test-login/
    Содержит локаторы и методы взаимодействия с элементами страницы.
    """

    # Локаторы (tuple: (By.<METHOD>, "value"))
    USERNAME = (By.ID, "username")      # поле ввода username
    PASSWORD = (By.ID, "password")      # поле ввода password
    SUBMIT = (By.ID, "submit")          # кнопка отправки формы

    def __init__(self, driver):
        # driver — экземпляр Selenium WebDriver, передаётся из теста
        self.driver = driver
        # WebDriverWait будет использоваться в методах для ожидания элементов
        self.wait = WebDriverWait(self.driver, 10)

    def open(self, url: str):
        """Открыть страницу логина по URL"""
        self.driver.get(url)

    def login(self, username: str, password: str):
        """
        Ввести логин и пароль и кликнуть Submit.
        Используем умные ожидания, чтобы элементы были готовы.
        """
        # дождаться появления поля username и ввести текст
        self.wait.until(EC.presence_of_element_located(self.USERNAME)).send_keys(username)
        # дождаться поля password и ввести текст
        self.wait.until(EC.presence_of_element_located(self.PASSWORD)).send_keys(password)
        # дождаться кнопки submit и кликнуть
        self.wait.until(EC.element_to_be_clickable(self.SUBMIT)).click()

    def get_success_message_element(self):
        """
        На странице успешного входа текст находится внутри <strong>.
        Возвращаем элемент с текстом подтверждения входа.
        """
        return self.wait.until(
            EC.presence_of_element_located((By.XPATH, "//strong[contains(text(),'Congratulations')]"))
        )

    def get_error_element(self):
        """Если логин неуспешен — страница показывает элемент с id='error'"""
        return self.wait.until(
            EC.presence_of_element_located((By.ID, "error"))
        )
