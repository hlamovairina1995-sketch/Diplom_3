import allure

from data import (
    CONSTRUCTOR_HEADING,
    FEED_HEADING,
    INGREDIENT_DIALOG_HEADING,
    INGREDIENT_NUTRITION_LABELS,
)
from pages.constructor_page import ConstructorPage
from pages.feed_page import FeedPage
from settings import CONSTRUCTOR_PATH, FEED_PATH


@allure.feature("Основная функциональность")
class TestConstructor:
    @allure.title("Переход в «Конструктор» из ленты заказов")
    def test_navigate_to_constructor(self, browser):
        page = ConstructorPage(browser)
        page.open(FEED_PATH)

        page.go_to_constructor()

        assert page.at_path(CONSTRUCTOR_PATH)
        assert page.heading() == CONSTRUCTOR_HEADING

    @allure.title("Переход в «Ленту заказов» из конструктора")
    def test_navigate_to_order_feed(self, browser):
        page = FeedPage(browser)
        page.open(CONSTRUCTOR_PATH)

        page.go_to_feed()

        assert page.at_path(FEED_PATH)
        assert page.heading() == FEED_HEADING

    @allure.title("Клик по ингредиенту открывает окно с его деталями")
    def test_open_ingredient_details(self, browser):
        page = ConstructorPage(browser)
        page.open(CONSTRUCTOR_PATH)
        expected_name = page.bun_name()

        page.open_bun_details()

        assert page.ingredient_dialog_title() == INGREDIENT_DIALOG_HEADING
        assert page.ingredient_details() == (expected_name, INGREDIENT_NUTRITION_LABELS)

    @allure.title("Крестик закрывает окно деталей ингредиента")
    def test_close_ingredient_details(self, browser):
        page = ConstructorPage(browser)
        page.open(CONSTRUCTOR_PATH)
        page.open_bun_details()
        assert page.ingredient_dialog_title() == INGREDIENT_DIALOG_HEADING

        page.close_ingredient_dialog()

        assert page.ingredient_dialog_is_closed()

    @allure.title("После добавления соуса его счётчик увеличивается на единицу")
    def test_ingredient_counter_increases(self, browser):
        page = ConstructorPage(browser)
        page.open(CONSTRUCTOR_PATH)
        before = page.sauce_count()

        page.add_sauce()

        assert page.wait_for_sauce_count(before + 1) == before + 1
