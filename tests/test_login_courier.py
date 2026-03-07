import allure
import pytest

from api import Couriers
from helpers import GenDataForCourier


class TestPositiveLoginCourier:

    @allure.title("Запрос на авторизацию курьера")
    @allure.description("Тест проверяет возможность авторизации курьера")
    @allure.step("Авторизоваться под существующим курьером")
    def test_login_courier(self):
        payload = GenDataForCourier.courier_payload_static_credentials()
        response = Couriers.login_courier(payload)
        assert response.status_code == 200
        assert "id" in response.json()


class TestNegativeLoginCourier:
    @allure.title("Запрос на авторизацию курьера без одного обязательного поля")
    @allure.description(
        "Тест проверяет возможность авторизации курьера без одного обязательного поля"
    )
    @allure.step(
        "Авторизоваться под существующим курьером без передачи одного обязательного поля"
    )
    @pytest.mark.parametrize("field", ["login", "password"])
    def test_login_courier_without_one_field_error(self, field):
        payload = GenDataForCourier.courier_payload_static_credentials()
        copy_payload = payload.copy()
        copy_payload.pop(field)
        response = Couriers.login_courier(copy_payload)
        assert response.status_code == 400

    @allure.title("Запрос на авторизацию курьера c несуществующей парой логин-пароль")
    @allure.description(
        "Тест проверяет возможность авторизации курьера c несуществующей парой логин-пароль"
    )
    @allure.step("Авторизоваться под курьером, передав несуществующие логин и пароль")
    def test_login_courier_nonexistent_credentials_error(self):
        payload = GenDataForCourier.courier_payload_static_nonexistent_credentials()
        response = Couriers.login_courier(payload)
        assert response.status_code == 404

    @allure.step("Авторизоваться под курьером, передав несуществующий пароль")
    def test_login_wrong_password_error(self):
        payload = GenDataForCourier.courier_payload_static_credentials()
        wrong_payload = payload.copy()
        wrong_payload["password"] = wrong_payload["password"] + "wrong"
        response = Couriers.login_courier(wrong_payload)
        assert response.status_code == 404

    @allure.step("Авторизоваться под курьером, передав несуществующий логин")
    def test_login_wrong_password_error(self):
        payload = GenDataForCourier.courier_payload_static_credentials()
        wrong_payload = payload.copy()
        wrong_payload["login"] = wrong_payload["login"] + "wrong"
        response = Couriers.login_courier(wrong_payload)
        assert response.status_code == 404
