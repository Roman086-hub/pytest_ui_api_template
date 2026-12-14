from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class AuthPage:

    def __init__(self, driver) -> None:
        self.__url = "https://ru.yougile.com/team/"
        self.__driver = driver

    def go(self):
        self.__driver.get(self.__url)

    def login_as(self, email: str, password: str):
        self.__driver.find_element(By.CSS_SELECTOR, "input[placeholder='example@mail.ru']").send_keys(email)
        self.__driver.find_element(By.CSS_SELECTOR, "input[placeholder='Введите пароль']").send_keys(password)
        self.__driver.find_element(By.CSS_SELECTOR, "div[role='button']").click()

    def get_current_url(self):
        return self.__driver.current_url
