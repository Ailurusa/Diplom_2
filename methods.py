import requests

from urls import BASE_URL, REGISTER, LOGIN, DELETE, ING, ORDER


class Methods:

    def create_user(self, params):
        response = requests.post(f"{BASE_URL}{REGISTER}", json=params)
        return response.status_code, response.json()

    def login_user(self, params):
        response = requests.post(f"{BASE_URL}{LOGIN}", json=params)
        return response.status_code, response.json()

    def delete_user(self, user_id):
        response = requests.delete(f'{BASE_URL}{DELETE}{user_id}')
        return response.status_code, response.json()

    def update_user(self, token, data):
        headers = {"Authorization": token}
        response = requests.patch(f"{BASE_URL}{DELETE}", json=data, headers=headers)
        return response.status_code, response.json()

    def get_ingredients(self):
        response = requests.get(f"{BASE_URL}{ING}")
        return response.status_code, response.json()

    def create_order(self, ingredients, token=None):
        headers = {}
        if token:
            headers["Authorization"] = token
        response = requests.post(f"{BASE_URL}{ORDER}", json={"ingredients": ingredients}, headers=headers)
        try:
            return response.status_code, response.json()
        except Exception:
            return response.status_code, response.text

    def get_user_orders(self, token=None):
        headers = {}
        if token:
            headers["Authorization"] = token
        response = requests.get(f"{BASE_URL}{ORDER}", headers=headers)
        return response.status_code, response.json()
