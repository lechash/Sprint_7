import pytest
from api import create_courier, delete_courier, login_courier
from data import CourierTestData
from helpers import generate_random_string

@pytest.fixture(scope="function")
def courier_credentials():
    # Фикстура создаёт курьера и возвращает его учётные данные. Удаляет после теста.
    login = generate_random_string(10)
    password = generate_random_string(10)

    courier_data = {
        "login": login,
        "password": password,
        "firstName": generate_random_string(10)
    }

    response = create_courier(courier_data)
    assert response.status_code == 201, f"Не удалось создать курьера: {response.text}"

    yield {"login": login, "password": password}

    # Teardown: удаляем курьера по ID
    login_response = login_courier({"login": login, "password": password})
    if login_response.status_code == 200:
        courier_id = login_response.json().get("id")
        if courier_id:
            delete_response = delete_courier(courier_id)
            if delete_response.status_code != 200:
                print(f"Предупреждение: не удалось удалить курьера с ID {courier_id}")

@pytest.fixture(scope="function")
def registered_courier():
    # Курьер, который уже зарегистрирован (для тестов дублирования).
    credentials = courier_credentials()
    return credentials
