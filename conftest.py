import allure
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService

from pages.constructor_page import ConstructorPage
from pages.feed_page import FeedPage
from pages.login_page import LoginPage
from settings import CHROMEDRIVER_PATH, GECKODRIVER_PATH, UI_TIMEOUT
from user_setup import create_registered_user


@pytest.fixture(params=("chrome", "firefox"))
def browser(request):
    factories = {
        "chrome": (
            webdriver.Chrome, webdriver.ChromeOptions, ChromeService,
            "--headless=new", CHROMEDRIVER_PATH,
        ),
        "firefox": (
            webdriver.Firefox, webdriver.FirefoxOptions, FirefoxService,
            "-headless", GECKODRIVER_PATH,
        ),
    }
    name = request.param
    create, make_options, make_service, headless, driver_path = factories[name]
    options = make_options()
    options.add_argument(headless)
    driver = create(
        options=options,
        service=make_service(executable_path=driver_path),
    )
    request.addfinalizer(driver.quit)
    allure.dynamic.parameter("версия браузера", driver.capabilities["browserVersion"])
    driver.set_window_size(1440, 1000)
    driver.set_page_load_timeout(UI_TIMEOUT)
    return driver


@pytest.fixture
def registered_user(request):
    return create_registered_user(request.addfinalizer)


@pytest.fixture
def prepared_order(browser, registered_user):
    LoginPage(browser).sign_in(registered_user)
    constructor = ConstructorPage(browser)
    constructor.add_bun()
    constructor.add_sauce()
    constructor_tab = browser.current_window_handle
    feed = FeedPage(browser)
    feed_tab = feed.open_live_feed()
    return constructor, constructor_tab, feed, feed_tab
