from selenium.webdriver.common.by import By


class HeaderLocators:
    CONSTRUCTOR_LINK = (By.CSS_SELECTOR, 'header a[href="/"]:has(p)')
    FEED_LINK = (By.CSS_SELECTOR, 'header a[href="/feed"]')


class ConstructorLocators:
    HEADING = (By.CSS_SELECTOR, 'section[class*="BurgerIngredients_ingredients__"] > h1')
    FIRST_BUN = (
        By.XPATH,
        "(//h2[normalize-space()='Булки']/following-sibling::ul[1]"
        "//a[starts-with(@href, '/ingredient/')])[1]",
    )
    FIRST_SAUCE = (
        By.XPATH,
        "(//h2[normalize-space()='Соусы']/following-sibling::ul[1]"
        "//a[starts-with(@href, '/ingredient/')])[1]",
    )
    INGREDIENT_IMAGE = (By.CSS_SELECTOR, "img")
    SAUCE_COUNTER = (
        FIRST_SAUCE[0],
        FIRST_SAUCE[1] + "//p[contains(@class, 'counter__num__')]",
    )
    DROP_ZONE = (
        By.CSS_SELECTOR,
        'section[class*="BurgerConstructor_basket__"] .constructor-element_pos_top',
    )
    BUN_IN_BASKET = (
        By.CSS_SELECTOR, ".constructor-element_pos_top .constructor-element__text"
    )
    FILLING_IN_BASKET = (
        By.CSS_SELECTOR,
        '[class*="BurgerConstructor_basket__listContainer__"] .constructor-element__text',
    )
    SUBMIT_ORDER = (By.XPATH, "//button[normalize-space()='Оформить заказ']")


class ModalLocators:
    INGREDIENT_HEADING = (
        By.CSS_SELECTOR,
        'section[class*="Modal_modal_opened__"] h2[class*="Modal_modal__title_modified__"]',
    )
    INGREDIENT_NAME = (
        By.CSS_SELECTOR,
        'section[class*="Modal_modal_opened__"] [class*="Modal_modal__contentBox__"] > p',
    )
    NUTRITION_LABELS = (
        By.CSS_SELECTOR,
        'section[class*="Modal_modal_opened__"] [class*="Modal_modal__statsList__"] li > p:first-child',
    )
    CLOSE = (
        By.CSS_SELECTOR,
        'section[class*="Modal_modal_opened__"] button[class*="Modal_modal__close"]',
    )
    ORDER_NUMBER = (
        By.XPATH,
        "//section[contains(@class, 'Modal_modal_opened__')]"
        "//p[normalize-space()='идентификатор заказа']/preceding-sibling::h2[1]",
    )


class LoginLocators:
    EMAIL = (By.CSS_SELECTOR, 'form input[name="name"][type="text"]')
    PASSWORD = (By.CSS_SELECTOR, 'form input[type="password"]')
    SUBMIT = (By.XPATH, "//form//button[normalize-space()='Войти']")


class FeedLocators:
    HEADING = (By.CSS_SELECTOR, '[class*="OrderFeed_orderFeed__"] > h1')
    COUNTER_UNDER_LABEL = (By.XPATH, "//p[normalize-space()='{label}']/following-sibling::p[1]")
    IN_PROGRESS_NUMBER = (
        By.XPATH,
        "//p[normalize-space()='В работе:']/following-sibling::ul[2]"
        "/li[number(normalize-space())={number}]",
    )
