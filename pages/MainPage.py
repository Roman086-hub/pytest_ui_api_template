from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class MainPage:

    def __init__(self, driver) -> None:
        self.__driver = driver

    def get_current_url(self) -> str:
        return self.__driver.current_url

    def open_menu(self):
        WebDriverWait(self.__driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".truncate.ml-6.text-14.leading-4"))
                                       ).click()


    def get_account_info(self) -> str:
        name = self.__driver.find_element(By.CSS_SELECTOR, "input[placeholder='Отображаемое имя…']")
        return name.get_attribute("value")
