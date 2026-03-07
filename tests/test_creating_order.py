import allure
import pytest

from api import Orders
from helpers import GenDataForOdred


class TestCreateOrder:

    @allure.title("Запрос на создание заказа")
    @allure.description(
        "Тест проверяет возможность создания заказа: можно указать один из цветов — BLACK или GREY, можно указать оба цвета,можно совсем не указывать цвет,тело ответа содержит track. "
    )
    @allure.step("Создать заказ")
    @pytest.mark.parametrize("color", [["BLACK"], ["GREY"], ["BLACK", "GREY"], []])
    def test_create_order(self, color):
        payload = GenDataForOdred.order_payload_without_color()
        copy_payload = payload.copy()
        copy_payload["color"] = color
        response = Orders.create_order(copy_payload)
        assert response.status_code == 201
        assert "track" in response.json()
