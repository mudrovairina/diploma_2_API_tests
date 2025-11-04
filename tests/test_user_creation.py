import allure
import pytest

from api.user_api import register_user
from data.messages import USER_ALREADY_EXISTS, MISSING_FIELDS
from helpers.user_generator import generate_payload

@allure.epic("Stellar Burgers API")
@allure.feature("Создание пользователя")
class TestCreateUser:

    @allure.title("Успешное создание пользователя")
    def test_create_user_success(self, user_payload_with_cleanup):
        payload = user_payload_with_cleanup

        with allure.step("Отправка запроса на создание пользователя"):
            response = register_user(payload)

        with allure.step("Проверка статуса ответа"):
            assert response.status_code == 200, (
                f"Ожидался 200, получен {response.status_code}"
            )

        with allure.step("Проверка тела ответа"):
            body = response.json()
            assert body.get("success") is True, (
                "Флаг 'success' должен быть True"
            )
            assert "accessToken" in body, (
                "В ответе должен присутствовать accessToken"
            )

    @allure.title("Создание пользователя, который уже зарегистрирован")
    def test_create_existing_user(self, registered_user):
        payload = registered_user["payload"]

        with allure.step("Отправка запроса повторной регистрации"):
            response = register_user(payload)

        with allure.step("Проверка статуса ответа"):
            assert response.status_code == 403, (
                f"Ожидался 403, получен {response.status_code}"
            )

        with allure.step("Проверка тела ответа"):
            body = response.json()
            assert body.get("success") is False, (
                "Флаг 'success' должен быть False"
            )
            assert body.get("message") == USER_ALREADY_EXISTS, (
                f"Ожидалось сообщение '{USER_ALREADY_EXISTS}', "
                f"получено '{body.get('message')}'"
            )

    @allure.title("Создание пользователя без обязательного поля")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_missing_field(self, missing_field):
        """
        Проверяет, что сервер возвращает 403 при отсутствии обязательного поля.
        """
        payload = generate_payload()
        # Убираем одно из обязательных полей
        payload.pop(missing_field)

        with allure.step(
                f"Отправка запроса с отсутствующим полем '{missing_field}'"
        ):
            response = register_user(payload)

        with allure.step("Проверка статуса ответа"):
            assert response.status_code == 403, (
                f"Ожидался 403, получен {response.status_code}"
            )

        with allure.step("Проверка тела ответа"):
            body = response.json()
            assert body.get("success") is False, (
                "Флаг 'success' должен быть False"
            )
            assert body.get("message") == MISSING_FIELDS, (
                f"Ожидалось сообщение '{MISSING_FIELDS}', "
                f"получено '{body.get('message')}'"
            )
