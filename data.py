from dataclasses import dataclass, field


CONSTRUCTOR_HEADING = "Соберите бургер"
FEED_HEADING = "Лента заказов"
INGREDIENT_DIALOG_HEADING = "Детали ингредиента"
ORDER_NUMBER_PLACEHOLDER = "9999"

ALL_TIME_COUNTER = "Выполнено за все время:"
TODAY_COUNTER = "Выполнено за сегодня:"
INGREDIENT_NUTRITION_LABELS = ("Калории,ккал", "Белки, г", "Жиры, г", "Углеводы, г")


@dataclass(frozen=True)
class TestUser:
    email: str
    name: str
    password: str = field(repr=False)
