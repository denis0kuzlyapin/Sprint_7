import requests
from constants import *


class Couriers:

    def create_courier(payload):
        return requests.post(f"{Url.BASE_URL}{Endpoint.COURIER_CREATE}", json=payload)

    def login_courier(payload):
        return requests.post(f"{Url.BASE_URL}{Endpoint.COURIER_LOOGIN}", json=payload)

    def delete_courier(courier_id):
        return requests.delete(f"{Url.BASE_URL}{Endpoint.COURIER_DEL}/{courier_id}")


class Orders:

    def create_order(payload):
        return requests.post(f"{Url.BASE_URL}{Endpoint.ORDER_CREATE}", json=payload)

    def get_list_orders():
        return requests.get(f"{Url.BASE_URL}{Endpoint.ORDER_GET_LIST}")
