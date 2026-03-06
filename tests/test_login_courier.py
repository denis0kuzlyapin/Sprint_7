import allure
import pytest

from api import *


class TestPositiveLoginCourier:

    @allure.title("Запрос на авторизацию курьера")
    @allure.description("Тест проверяет возможность авторизации курьера")
    def test_login_courier(self, courier_payload_static_credentials):
        response = Couriers.login_courier(courier_payload_static_credentials)
        assert response.status_code == 200
        assert "id" in response.json()


class TestNegativeLoginCourier:
    @allure.title("Запрос на авторизацию курьера без одного обязательного поля")
    @allure.description(
        "Тест проверяет возможность авторизации курьера без одного обязательного поля"
    )
    @pytest.mark.parametrize("field", ["login", "password"])
    def test_login_courier_without_one_field_error(
        self, courier_payload_static_credentials, field
    ):
        copy_payload = courier_payload_static_credentials.copy()
        copy_payload.pop(field)
        response = Couriers.login_courier(copy_payload)
        assert response.status_code == 400

    @allure.title("Запрос на авторизацию курьера c несуществующей парой логин-пароль")
    @allure.description(
        "Тест проверяет возможность авторизации курьера c несуществующей парой логин-пароль"
    )
    def test_login_courier_nonexistent_credentials_error(
        self, courier_payload_static_nonexistent_credentials
    ):
        response = Couriers.login_courier(
            courier_payload_static_nonexistent_credentials
        )
        assert response.status_code == 404

    def test_login_wrong_password_error(self, courier_payload_static_credentials):
        wrong_payload = courier_payload_static_credentials.copy()
        wrong_payload["password"] = wrong_payload["password"] + "wrong"
        response = Couriers.login_courier(wrong_payload)
        assert response.status_code == 404

    def test_login_wrong_password_error(self, courier_payload_static_credentials):
        wrong_payload = courier_payload_static_credentials.copy()
        wrong_payload["login"] = wrong_payload["login"] + "wrong"
        response = Couriers.login_courier(wrong_payload)
        assert response.status_code == 404
