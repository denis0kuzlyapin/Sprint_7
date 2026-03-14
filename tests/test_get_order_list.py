import allure
import pytest

from api import Orders


class TestCreateOrder:

    @allure.title("Запрос на получение списка заказов")
    @allure.step("Получить список всех заказов")
    def test_get_order_list(self):
        response = Orders.get_list_orders()
        assert response.status_code == 200
        assert "orders" in response.json()
        assert type(response.json()["orders"]) == list
