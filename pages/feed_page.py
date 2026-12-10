import allure
from selenium.webdriver.support import expected_conditions as ec

from data import ALL_TIME_COUNTER
from locators import FeedLocators as Feed
from pages.base_page import BasePage
from settings import FEED_PATH


class FeedPage(BasePage):
    @allure.step("Дождаться заголовка ленты заказов")
    def heading(self):
        return self.wait.until(ec.visibility_of_element_located(Feed.HEADING)).text

    @allure.step("Открыть ленту заказов в отдельной вкладке")
    def open_live_feed(self):
        self.driver.switch_to.new_window("tab")
        self.open(FEED_PATH)
        self.counter(ALL_TIME_COUNTER)
        return self.driver.current_window_handle

    @allure.step("Прочитать значение «{label}»")
    def counter(self, label):
        by, selector = Feed.COUNTER_UNDER_LABEL
        locator = by, selector.format(label=label)
        return int(self.wait.until(ec.visibility_of_element_located(locator)).text)

    @allure.step("Дождаться роста счётчика «{label}»")
    def wait_for_counter_above(self, label, previous):
        by, selector = Feed.COUNTER_UNDER_LABEL
        locator = by, selector.format(label=label)
        self.wait.until(
            lambda driver: int(driver.find_element(*locator).text) > previous,
            message=f"Счётчик «{label}» не вырос относительно {previous}",
        )
        return self.counter(label)

    @allure.step("Найти заказ {number} в колонке «В работе»")
    def wait_for_order_in_progress(self, number):
        by, selector = Feed.IN_PROGRESS_NUMBER
        locator = by, selector.format(number=number)
        order = self.wait.until(
            ec.visibility_of_element_located(locator),
            message=f"Заказ {number} не появился в колонке «В работе»",
        )
        return int(order.text)
