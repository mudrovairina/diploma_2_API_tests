import requests

from api.endpoints import REGISTER_USER_URL, LOGIN_USER_URL, DELETE_USER_URL


def register_user(payload):
    """Создание нового пользователя."""
    response = requests.post(REGISTER_USER_URL, json=payload)
    return response

def login_user(payload):
    """Вход пользователя."""
    response = requests.post(LOGIN_USER_URL, json=payload)
    return response

def delete_user(token):
    """Удаляет пользователя по токену (cleanup)."""
    headers = {"Authorization": token}
    response = requests.delete(DELETE_USER_URL, headers=headers)
    return response
