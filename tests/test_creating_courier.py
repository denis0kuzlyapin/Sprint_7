import allure
import pytest

from api import *


class TestPositiveCreatingCourier:

    @allure.title("Отправка запроса на регистрацию курьера")
    @allure.description(
        "Тест проверяет возможность создания курьера, а также тело ответа и статус код в рамках одного запроса"
    )
    def test_create_courier(self, courier_payload):
        response = Couriers.create_courier(courier_payload)
        assert response.status_code == 201
        assert response.json()["ok"] == True

    @allure.title("Создания курьера без передачи firstName")
    @allure.description(
        "Тест проверяет возможность создания курьера без передачи firstName"
    )
    def test_create_courier_without_firstname(self, courier_payload):
        copy_payload = courier_payload.copy()
        copy_payload.pop("firstName")
        response = Couriers.create_courier(copy_payload)
        assert response.status_code == 201


class TestNegativeCreatingCourier:

    @allure.title("Попытка создания двух одинаковых курьеров")
    @allure.description(
        "Тест проверяет отсутствие возможности создания двух одинаковых курьеров"
    )
    def test_double_create_courier_error(self, courier_payload):
        response_1 = Couriers.create_courier(courier_payload)
        response_2 = Couriers.create_courier(courier_payload)
        assert response_1.status_code == 201
        assert response_2.status_code == 409

    @allure.title("Попытка создания курьера без передачи всех обязательных полей")
    @allure.description(
        "Тест проверяет отсутствие возможности создания курьера без передачи всех обязательных полей"
    )
    @pytest.mark.parametrize("field", ["login", "password"])
    def test_create_courier_without_mandatory_field_error(self, courier_payload, field):
        copy_payload = courier_payload.copy()
        copy_payload.pop(field)
        response = Couriers.create_courier(copy_payload)
        assert response.status_code == 400
