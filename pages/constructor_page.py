import allure
from selenium.webdriver.support import expected_conditions as ec

from data import ORDER_NUMBER_PLACEHOLDER
from locators import ConstructorLocators as Constructor
from locators import ModalLocators as Modal
from pages.base_page import BasePage


class ConstructorPage(BasePage):
    @allure.step("Дождаться заголовка конструктора")
    def heading(self):
        return self.wait.until(ec.visibility_of_element_located(Constructor.HEADING)).text

    @allure.step("Прочитать название булочки")
    def bun_name(self):
        card = self.wait.until(ec.visibility_of_element_located(Constructor.BUN))
        return card.find_element(*Constructor.INGREDIENT_IMAGE).get_attribute("alt")

    @allure.step("Открыть карточку булочки")
    def open_bun_details(self):
        self.click(Constructor.BUN)

    @allure.step("Прочитать заголовок окна ингредиента")
    def ingredient_dialog_title(self):
        return self.wait.until(ec.visibility_of_element_located(Modal.INGREDIENT_HEADING)).text

    @allure.step("Прочитать название и характеристики ингредиента")
    def ingredient_details(self):
        name = self.wait.until(ec.visibility_of_element_located(Modal.INGREDIENT_NAME)).text
        fields = self.wait.until(ec.visibility_of_all_elements_located(Modal.NUTRITION_FIELDS))
        texts = [field.text for field in fields]
        return name, tuple(text for text in texts if not text.isdecimal())

    @allure.step("Закрыть окно ингредиента крестиком")
    def close_ingredient_dialog(self):
        self.click(Modal.CLOSE)

    @allure.step("Дождаться закрытия окна ингредиента")
    def ingredient_dialog_is_closed(self):
        return self.wait.until(ec.invisibility_of_element_located(Modal.INGREDIENT_HEADING))

    @allure.step("Перетащить ингредиент в конструктор")
    def _drag_to_basket(self, ingredient_locator):
        ingredient = self.wait.until(ec.visibility_of_element_located(ingredient_locator))
        basket = self.wait.until(ec.visibility_of_element_located(Constructor.DROP_ZONE))
        self.driver.execute_async_script(
            """
            const [source, target, done] = arguments;
            const dataTransfer = new DataTransfer();
            source.scrollIntoView({block: 'center', inline: 'nearest'});

            function dispatch(type, element) {
                const {x, y, width, height} = element.getBoundingClientRect();
                element.dispatchEvent(new DragEvent(type, {
                    bubbles: true,
                    cancelable: true,
                    dataTransfer,
                    clientX: x + width / 2,
                    clientY: y + height / 2
                }));
            }

            dispatch('dragstart', source);
            requestAnimationFrame(() => {
                dispatch('dragenter', target);
                dispatch('dragover', target);
                requestAnimationFrame(() => {
                    dispatch('drop', target);
                    dispatch('dragend', source);
                    done();
                });
            });
            """,
            ingredient,
            basket,
        )

    @allure.step("Добавить булочку")
    def add_bun(self):
        name = self.bun_name()
        self._drag_to_basket(Constructor.BUN)
        self.wait.until(ec.text_to_be_present_in_element(Constructor.BUN_IN_BASKET, name))

    @allure.step("Добавить соус")
    def add_sauce(self):
        self._drag_to_basket(Constructor.SAUCE)
        self.wait.until(ec.visibility_of_element_located(Constructor.FILLING_IN_BASKET))

    @allure.step("Прочитать счётчик соуса")
    def sauce_count(self):
        counter = self.wait.until(ec.presence_of_element_located(Constructor.SAUCE_COUNTER))
        return int(counter.get_property("textContent"))

    @allure.step("Дождаться значения счётчика соуса {expected}")
    def wait_for_sauce_count(self, expected):
        self.wait.until(
            lambda driver: int(
                driver.find_element(*Constructor.SAUCE_COUNTER).get_property("textContent")
            ) == expected
        )
        return self.sauce_count()

    @allure.step("Оформить заказ и прочитать его номер")
    def submit_order(self):
        self.click(Constructor.SUBMIT_ORDER)

        def confirmed_order_number(driver):
            number = driver.find_element(*Modal.ORDER_NUMBER).text.strip()
            if number.isdecimal() and number != ORDER_NUMBER_PLACEHOLDER:
                return int(number)
            return False

        return self.wait.until(
            confirmed_order_number,
            message="В окне заказа не появился номер заказа",
        )
