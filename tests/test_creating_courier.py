import allure
import pytest

from helpers import GenDataForCourier
from api import Couriers


class TestPositiveCreatingCourier:

    @allure.title("Отправка запроса на регистрацию курьера")
    @allure.description(
        "Тест проверяет возможность создания курьера, а также тело ответа и статус код в рамках одного запроса"
    )
    @allure.step("Создать курьера")
    def test_create_courier(self, delete_courier_after_test):
        payload = GenDataForCourier.courier_payload()
        response = Couriers.create_courier(payload)
        assert response.status_code == 201
        assert response.json()["ok"] == True

        # Получаем ID курьера через логин
        login_response = Couriers.login_courier(
            {"login": payload["login"], "password": payload["password"]}
        )
        courier_id = login_response.json()["id"]

        # Добавляем ID в список фикстуры
        delete_courier_after_test.append(courier_id)

    @allure.title("Создания курьера без передачи firstName")
    @allure.description(
        "Тест проверяет возможность создания курьера без передачи firstName"
    )
    @allure.step("Создать курьера без firstName")
    def test_create_courier_without_firstname(self, delete_courier_after_test):
        payload = GenDataForCourier.courier_payload()
        copy_payload = payload.copy()
        copy_payload.pop("firstName")
        response = Couriers.create_courier(copy_payload)
        assert response.status_code == 201

        # Получаем ID курьера через логин
        login_response = Couriers.login_courier(
            {"login": payload["login"], "password": payload["password"]}
        )
        courier_id = login_response.json()["id"]

        # Добавляем ID в список фикстуры
        delete_courier_after_test.append(courier_id)


class TestNegativeCreatingCourier:

    @allure.title("Попытка создания двух одинаковых курьеров")
    @allure.description(
        "Тест проверяет отсутствие возможности создания двух одинаковых курьеров"
    )
    @allure.step("Создать двух курьеров подряд")
    def test_double_create_courier_error(self, delete_courier_after_test):
        payload = GenDataForCourier.courier_payload()
        Couriers.create_courier(payload)
        response_2 = Couriers.create_courier(payload)
        assert response_2.status_code == 409

        # Получаем ID курьера через логин
        login_response = Couriers.login_courier(
            {"login": payload["login"], "password": payload["password"]}
        )
        courier_id = login_response.json()["id"]

        # Добавляем ID в список фикстуры
        delete_courier_after_test.append(courier_id)

    @allure.title("Попытка создания курьера без передачи всех обязательных полей")
    @allure.description(
        "Тест проверяет отсутствие возможности создания курьера без передачи всех обязательных полей"
    )
    @allure.step("Создать курьера без обязательного поля")
    @pytest.mark.parametrize("field", ["login", "password"])
    def test_create_courier_without_mandatory_field_error(self, field):
        payload = GenDataForCourier.courier_payload()
        copy_payload = payload.copy()
        copy_payload.pop(field)
        response = Couriers.create_courier(copy_payload)
        assert response.status_code == 400
