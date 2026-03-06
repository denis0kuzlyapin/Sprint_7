import requests
from constants import BASE_URL


class Couriers:

    def create_courier(payload):
        return requests.post(f"{BASE_URL}/api/v1/courier", json=payload)

    def login_courier(payload):
        return requests.post(f"{BASE_URL}/api/v1/courier/login", json=payload)


class Orders:

    def create_order(payload):
        return requests.post(f"{BASE_URL}/api/v1/orders", json=payload)

    def get_list_orders():
        return requests.get(f"{BASE_URL}/api/v1/orders")
