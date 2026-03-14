import pytest

from api import Couriers


@pytest.fixture
def delete_courier_after_test():

    courier_ids = []

    yield courier_ids

    for courier_id in courier_ids:
        Couriers.delete_courier(courier_id)
