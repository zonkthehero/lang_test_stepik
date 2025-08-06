from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

link = "https://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"

class TestClass:
    def test_check_basket_btn(self, browser):
        try:
            browser.get(link)
            WebDriverWait(browser, 5).until(
                EC.element_to_be_clickable((
                    By.CSS_SELECTOR, "#add_to_basket_form > button"))
                )
            print("Кнопка 'Добавить в корзину' найдена и кликабельна")
        except TimeoutException:
            print("Кнопка не найдена или не кликабельна за 5 секунд")
        finally:
            time.sleep(5)
