# conftest.py

import pytest
from selenium import webdriver

@pytest.fixture
def driver():
    """
    Фикстура pytest, создаёт WebDriver и корректно его закрывает.
    Scope по умолчанию function — фикстура выполняется для каждого теста.
    """
    # Создаём Chrome WebDriver. Если chromedriver не в PATH, укажи путь:
    # driver = webdriver.Chrome(executable_path="C:\\path\\to\\chromedriver.exe")
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    # teardown: после теста закроем браузер
    driver.quit()
