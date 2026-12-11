import allure
import pytest

from data import ALL_TIME_COUNTER, TODAY_COUNTER


@allure.feature("Лента заказов")
class TestOrderFeed:
    @allure.title("Счётчик «{label}» увеличивается после оформления заказа")
    @pytest.mark.parametrize(
        "label",
        [
            pytest.param(ALL_TIME_COUNTER, id="all-time"),
            pytest.param(TODAY_COUNTER, id="today"),
        ],
    )
    def test_order_counter_increases(self, prepared_order, label):
        constructor, constructor_tab, feed, feed_tab = prepared_order
        before = feed.counter(label)

        constructor.switch_to_tab(constructor_tab)
        order_number = constructor.submit_order()
        feed.switch_to_tab(feed_tab)

        assert order_number > 0
        assert feed.wait_for_counter_above(label, before) > before

    @allure.title("Номер оформленного заказа появляется в колонке «В работе»")
    def test_new_order_appears_in_progress(self, prepared_order):
        constructor, constructor_tab, feed, feed_tab = prepared_order

        constructor.switch_to_tab(constructor_tab)
        order_number = constructor.submit_order()
        feed.switch_to_tab(feed_tab)

        assert feed.wait_for_order_in_progress(order_number) == order_number
