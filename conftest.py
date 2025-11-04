import allure
import pytest

from helpers.user_generator import generate_payload
from api.user_api import *
from api.order_api import get_ingredients


@pytest.fixture
def user_payload_with_cleanup():
    """
    Фикстура создаёт нового пользователя и удаляет его после теста.
    Возвращает payload пользователя.
    """
    payload = generate_payload()
    yield payload

    with allure.step("Удаление созданного пользователя (постусловие)"):
        login_response = login_user(payload)
        if login_response.status_code == 200:
            token = login_response.json().get("accessToken")
            delete_user(token)

@pytest.fixture
def registered_user():
    """
    Создаёт и регистрирует пользователя перед тестом.
    После теста удаляет пользователя по токену.
    """
    payload = generate_payload()
    register_response = register_user(payload)

    assert register_response.status_code == 200, (
        f"Не удалось зарегистрировать пользователя, "
        f"код: {register_response.status_code}, "
        f"тело: {register_response.text}"
    )

    token = register_response.json().get("accessToken")
    yield {"payload": payload, "token": token}

    with allure.step(
            "Удаление зарегистрированного пользователя (постусловие)"
    ):
        if token:
            delete_user(token)

@pytest.fixture
def valid_ingredients():
    response = get_ingredients()
    assert response.status_code == 200, (
        "Не удалось получить список ингредиентов"
    )
    data = response.json()
    ids = [item["_id"] for item in data["data"][:2]]
    return ids
