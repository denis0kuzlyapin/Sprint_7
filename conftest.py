import pytest
from helpers import GenDataForCourier, GenDataForOdred


@pytest.fixture
def courier_payload():
    return GenDataForCourier.gen_courier()


@pytest.fixture
def courier_payload_static_credentials():
    return {
        "login": GenDataForCourier.static_login(),
        "password": GenDataForCourier.static_password(),
    }


@pytest.fixture
def courier_payload_static_nonexistent_credentials():
    return {
        "login": GenDataForCourier.static_nonexistent_login(),
        "password": GenDataForCourier.static_nonexistent_password(),
    }


@pytest.fixture
def order_payload_without_color():
    return {
        "lastName": GenDataForOdred.gen_last_name_from_create_order(),
        "address": GenDataForOdred.gen_address_from_create_order(),
        "metroStation": GenDataForOdred.gen_metro_station_from_create_order(),
        "phone": GenDataForOdred.gen_phone_from_create_order(),
        "rentTime": GenDataForOdred.gen_rent_time_from_create_order(),
        "deliveryDate": GenDataForOdred.gen_delivery_date_from_create_order(),
        "comment": GenDataForOdred.gen_comment_from_create_order(),
    }
