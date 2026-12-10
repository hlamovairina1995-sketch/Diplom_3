from dataclasses import asdict
from uuid import uuid4

import allure
import requests

from data import TestUser
from settings import API_TIMEOUT, BASE_URL, REGISTER_PATH, USER_PATH


def _new_test_user():
    unique_id = uuid4().hex
    return TestUser(
        email=f"stellar-ui-{unique_id}@example.com",
        name=f"UI Test {unique_id[:8]}",
        password=f"Test-{uuid4().hex}!",
    )


def _delete_test_user(token):
    with allure.step("Удалить временного пользователя через API"):
        response = requests.delete(
            BASE_URL + USER_PATH, headers={"Authorization": token}, timeout=API_TIMEOUT
        )
        response.raise_for_status()
        assert response.json()["success"] is True


def create_registered_user(add_cleanup):
    user = _new_test_user()
    with allure.step("Создать временного пользователя через API"):
        response = requests.post(
            BASE_URL + REGISTER_PATH, json=asdict(user), timeout=API_TIMEOUT
        )
        response.raise_for_status()
        token = response.json()["accessToken"]

        def cleanup():
            _delete_test_user(token)

        add_cleanup(cleanup)
    return user
