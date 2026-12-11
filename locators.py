from selenium.webdriver.common.by import By


class HeaderLocators:
    CONSTRUCTOR_LINK = (By.CSS_SELECTOR, 'header a[href="/"]:has(p)')
    FEED_LINK = (By.CSS_SELECTOR, 'header a[href="/feed"]')


class ConstructorLocators:
    HEADING = (By.CSS_SELECTOR, 'section[class*="BurgerIngredients_ingredients__"] > h1')
    BUN = (
        By.CSS_SELECTOR,
        'a[href^="/ingredient/"]:has(img[alt="Краторная булка N-200i"])',
    )
    SAUCE_CARD = 'a[href^="/ingredient/"]:has(img[alt="Соус фирменный Space Sauce"])'
    SAUCE = (By.CSS_SELECTOR, SAUCE_CARD)
    INGREDIENT_IMAGE = (By.CSS_SELECTOR, "img")
    SAUCE_COUNTER = (
        By.CSS_SELECTOR,
        SAUCE_CARD + ' p[class*="counter__num__"]',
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
    NUTRITION_FIELDS = (
        By.CSS_SELECTOR,
        'section[class*="Modal_modal_opened__"] [class*="Modal_modal__statsList__"] li > p',
    )
    CLOSE = (
        By.CSS_SELECTOR,
        'section[class*="Modal_modal_opened__"] button[class*="Modal_modal__close"]',
    )
    ORDER_NUMBER = (
        By.XPATH,
        "//section[contains(@class, 'Modal_modal_opened__')]"
        "//h2[contains(@class, 'Modal_modal__title_shadow__')]",
    )


class LoginLocators:
    EMAIL = (By.CSS_SELECTOR, 'form input[name="name"][type="text"]')
    PASSWORD = (By.CSS_SELECTOR, 'form input[type="password"]')
    SUBMIT = (By.XPATH, "//form//button[normalize-space()='Войти']")


class FeedLocators:
    HEADING = (By.CSS_SELECTOR, '[class*="OrderFeed_orderFeed__"] > h1')
    COUNTER_UNDER_LABEL = (
        By.XPATH,
        "//div[p[normalize-space()='{label}']]/p[contains(@class, 'OrderFeed_number__')]",
    )
    IN_PROGRESS_NUMBER = (
        By.XPATH,
        "//div[p[normalize-space()='В работе:']]/ul[contains(@class, 'OrderFeed_orderListReady__')]"
        "/li[number(normalize-space())={number}]",
    )
