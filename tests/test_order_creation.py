import allure
from api.order_api import create_order
from data.messages import ORDER_UNAUTHORIZED, ORDER_MISSING_INGREDIENTS

@allure.epic("Stellar Burgers API")
@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией и валидными ингредиентами")
    def test_create_order_with_auth(self, registered_user, valid_ingredients):
        token = registered_user["token"]
        payload = {"ingredients": valid_ingredients}

        with allure.step("Отправка запроса и проверка ответа"):
            response = create_order(payload, token)
            body = response.json()

            assert (
                    response.status_code == 200
            ), f"Ожидался 200, получен {response.status_code}. Ответ: {body}"

            assert (
                    body.get("success") is True
            ), f"'success' должен быть True. Ответ: {body}"

            assert (
                    "order" in body and "number" in body["order"]
            ), f"'order.number' отсутствует. Ответ: {body}"

    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_auth(self, valid_ingredients):
        payload = {"ingredients": valid_ingredients}

        with allure.step("Отправка запроса на создание заказа без токена"):
            response = create_order(payload)  # токен не передаём
            body = response.json()

        with allure.step("Проверка статуса и сообщения об ошибке"):
            expected_status = 401

            assert response.status_code == expected_status, (
                f"Ожидался статус {expected_status}, "
                f"но получен {response.status_code}. Ответ: {body}"
            )

            assert body.get("message") == ORDER_UNAUTHORIZED, (
                f"Ожидалось сообщение '{ORDER_UNAUTHORIZED}', "
                f"но получено '{body.get('message')}'"
            )

    @allure.title("Создание заказа с авторизацией, но без ингредиентов")
    def test_create_order_without_ingredients(self, registered_user):
        token = registered_user["token"]
        payload = {"ingredients": []}  # пустой список

        with allure.step(
                "Отправка запроса на создание заказа без ингредиентов"
        ):
            response = create_order(payload, token)
            body = response.json()

        with allure.step("Проверка статуса и сообщения об ошибке"):
            expected_status = 400
            expected_message = ORDER_MISSING_INGREDIENTS

            assert response.status_code == expected_status, (
                f"Ожидался статус {expected_status}, но получен "
                f"{response.status_code}. Ответ: {body}"
            )
            assert body.get("message") == expected_message, (
                f"Ожидалось сообщение '{expected_message}', "
                f"но получено '{body.get('message')}'"
            )
            assert body.get("success") is False, (
                f"'success' должен быть False, но получено "
                f"{body.get('success')}"
            )

    @allure.title(
        "Создание заказа с авторизацией и неверным хешем ингредиентов"
    )
    def test_create_order_with_invalid_hash(self, registered_user):
        token = registered_user["token"]
        payload = {"ingredients": ["invalid_hash_1", "invalid_hash_2"]}

        with allure.step(
                "Отправка запроса на создание заказа с неверными хешами"
        ):
            response = create_order(payload, token)

        with allure.step("Проверка статуса ответа"):
            assert response.status_code == 500, (
                f"Ожидался статус 500, но получен {response.status_code}"
            )
            allure.attach(
                response.text,
                name="response_text",
                attachment_type=allure.attachment_type.TEXT
            )
