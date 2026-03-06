import allure
import pytest

from api import *


class TestCreateOrder:

    @allure.title("Запрос на создание заказа")
    @allure.description(
        "Тест проверяет возможность создания заказа: можно указать один из цветов — BLACK или GREY, можно указать оба цвета,можно совсем не указывать цвет,тело ответа содержит track. "
    )
    @pytest.mark.parametrize("color", [["BLACK"], ["GREY"], ["BLACK", "GREY"], []])
    def test_create_order(self, order_payload_without_color, color):
        copy_payload = order_payload_without_color.copy()
        copy_payload["color"] = color
        response = Orders.create_order(copy_payload)
        assert response.status_code == 201
        assert "track" in response.json()
