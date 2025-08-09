import pytest

import helpers
from methods import Methods


@pytest.fixture
def temp_user():
    cm = Methods()
    data = helpers.generate_user_data()
    cm.create_user(data)
    yield data


@pytest.fixture
def auth_token(temp_user):
    cm = Methods()
    login_data = {
        "email": temp_user["email"],
        "password": temp_user["password"]
    }
    status, resp = cm.login_user(login_data)
    return resp["accessToken"]


@pytest.fixture
def ingredient_ids():
    cm = Methods()
    status, data = cm.get_ingredients()
    return [item["_id"] for item in data["data"]]
