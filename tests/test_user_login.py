import allure

from api.user_api import login_user
from data.messages import INVALID_CREDENTIALS


@allure.epic("Stellar Burgers API")
@allure.feature("Логин пользователя")
class TestLoginUser:

    @allure.title("Успешный вход под существующим пользователем")
    def test_login_user_success(self, registered_user):
        payload = registered_user["payload"]

        with allure.step("Отправка запроса на логин"):
            response = login_user(payload)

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
                "В ответе должен присутствовать ключ 'accessToken'"
            )
            assert "refreshToken" in body, (
                "В ответе должен присутствовать ключ 'refreshToken'"
            )

    @allure.title("Вход с неверным логином и паролем")
    def test_login_with_invalid_credentials(self):
        payload = {
            "email": "nonexistent_user@example.com",
            "password": "wrong_password"
        }

        with allure.step("Отправка запроса на логин с неверными данными"):
            response = login_user(payload)

        with allure.step("Проверка статуса и сообщения об ошибке"):
            expected_status = 401
            expected_message = INVALID_CREDENTIALS

            actual_status = response.status_code
            actual_message = response.json().get("message")

            assert response.status_code == expected_status, (
                f"Ожидался статус {expected_status}, "
                f"но получен {actual_status}"
            )
            assert actual_message == expected_message, (
                f"Ожидалось сообщение '{expected_message}', "
                f"получено '{actual_message}'"
            )
