import allure
from selenium.webdriver.support import expected_conditions as ec

from locators import LoginLocators as Login
from pages.base_page import BasePage
from settings import CONSTRUCTOR_PATH, LOGIN_PATH


class LoginPage(BasePage):
    @allure.step("Войти в аккаунт тестового пользователя")
    def sign_in(self, user):
        self.open(LOGIN_PATH)
        self.wait.until(ec.visibility_of_element_located(Login.EMAIL)).send_keys(user.email)
        self.wait.until(ec.visibility_of_element_located(Login.PASSWORD)).send_keys(user.password)
        self.click(Login.SUBMIT)
        self.at_path(CONSTRUCTOR_PATH)
