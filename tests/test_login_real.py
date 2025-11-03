import allure
from pages.login_page import LoginPage
from selenium.webdriver.common.by import By

BASE_URL = "https://practicetestautomation.com/practice-test-login/"

@allure.title("Позитивный тест: успешный вход")
@allure.description("Проверяем, что пользователь с корректными данными успешно входит в систему.")
def test_login_success(driver):
    page = LoginPage(driver)

    with allure.step("Открываем страницу логина"):
        page.open(BASE_URL)

    with allure.step("Вводим корректные данные"):
        page.login("student", "Password123")

    with allure.step("Проверяем сообщение об успешном входе"):
        success_el = page.get_success_message_element()
        allure.attach(driver.get_screenshot_as_png(), name="Success Screenshot", attachment_type=allure.attachment_type.PNG)
        assert "Congratulations" in success_el.text


@allure.title("Негативный тест: неверный логин/пароль")
@allure.description("Проверяем, что при неверных данных отображается сообщение об ошибке.")
def test_login_failure(driver):
    page = LoginPage(driver)

    with allure.step("Открываем страницу логина"):
        page.open(BASE_URL)

    with allure.step("Вводим неверные данные"):
        page.login("wrong_user", "wrong_pass")

    with allure.step("Проверяем сообщение об ошибке"):
        error_el = page.get_error_element()
        allure.attach(driver.get_screenshot_as_png(), name="Error Screenshot", attachment_type=allure.attachment_type.PNG)
        assert "invalid" in error_el.text
