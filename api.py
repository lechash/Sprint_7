import requests
from urls_endpoints import *
import allure

TIMEOUT = 30

@allure.step("Создание курьера: POST {data}")
def create_courier(data):
    return requests.post(CREATE_COURIER, json=data, timeout=TIMEOUT)

@allure.step("Удаление курьера: DELETE {courier_id}")
def delete_courier(courier_id):
    return requests.delete(DELETE_COURIER + str(courier_id), timeout=TIMEOUT)

@allure.step("Авторизация курьера: POST {data}")
def login_courier(data):
    return requests.post(LOGIN_COURIER, json=data, timeout=TIMEOUT)

@allure.step("Создание заказа: POST {data}")
def create_order(data):
    return requests.post(CREATE_ORDER, json=data, timeout=TIMEOUT)

@allure.step("Получение списка заказов: GET")
def get_orders():
    return requests.get(GET_ORDERS, timeout=TIMEOUT)