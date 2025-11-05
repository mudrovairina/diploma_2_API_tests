import requests
from api.endpoints import CREATE_ORDER_URL, GET_INGREDIENTS_URL

def get_ingredients():
    return requests.get(GET_INGREDIENTS_URL)

def create_order(payload, token=None):
    headers = {"Authorization": token} if token else {}
    return requests.post(CREATE_ORDER_URL, json=payload, headers=headers)
