import allure
from selenium.common.exceptions import (
    ElementClickInterceptedException,
    StaleElementReferenceException,
)
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import WebDriverWait

from locators import HeaderLocators
from settings import BASE_URL, UI_TIMEOUT


class BasePage:
    @allure.step("Подготовить Page Object")
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(
            driver, UI_TIMEOUT, poll_frequency=0.15,
            ignored_exceptions=(StaleElementReferenceException,),
        )

    @allure.step("Открыть страницу {path}")
    def open(self, path):
        self.driver.get(BASE_URL + path)

    def click(self, locator):
        def click_when_uncovered(driver):
            element = ec.element_to_be_clickable(locator)(driver)
            if not element:
                return False
            try:
                element.click()
            except ElementClickInterceptedException:
                return False
            return True

        self.wait.until(click_when_uncovered, message=f"Не удалось кликнуть по {locator}")

    @allure.step("Перейти по ссылке «Конструктор»")
    def go_to_constructor(self):
        self.click(HeaderLocators.CONSTRUCTOR_LINK)

    @allure.step("Перейти по ссылке «Лента заказов»")
    def go_to_feed(self):
        self.click(HeaderLocators.FEED_LINK)

    @allure.step("Дождаться перехода на {path}")
    def at_path(self, path):
        return self.wait.until(ec.url_to_be(BASE_URL + path))

    @allure.step("Переключиться на вкладку")
    def switch_to_tab(self, handle):
        self.driver.switch_to.window(handle)
