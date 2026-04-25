import pytest
import allure
from api import create_courier
from data import CourierTestData, ERROR_CREATE_COURIER_DUPLICATION_LOGIN_ALREADY_EXISTS, ERROR_CREATE_COURIER_INSUFFICIENT_REGISTRATION_DATA

@allure.feature("Создание курьера")
class TestCourierCreation:

    @allure.story("Успешное создание курьера")
    @allure.title("Курьера можно создать с валидными данными")
    @allure.description("Проверяет, что курьер успешно создаётся при передаче всех обязательных полей")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_courier_success(self):
        courier_data = CourierTestData.get_valid_courier_data()
        response = create_courier(courier_data)

        assert response.status_code == 201, f"Ожидался код 201, получен {response.status_code}"
        assert response.json() == {"ok": True}, "Ответ не содержит {'ok': true}"

    @allure.story("Валидация обязательных полей")
    @allure.title("Запрос возвращает ошибку при отсутствии обязательного поля")
    @allure.description("Проверяет обработку ошибок при отсутствии обязательных полей: login или password")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_courier_missing_required_field(self, missing_field):
        courier_data = CourierTestData.get_courier_data_missing_field(missing_field)
        response = create_courier(courier_data)
        assert response.status_code == 400
        assert ERROR_CREATE_COURIER_INSUFFICIENT_REGISTRATION_DATA in response.text

    @allure.story("Уникальность логина")
    @allure.title("Нельзя создать двух одинаковых курьеров")
    @allure.description("Проверяет, что система не позволяет создать курьера с уже существующим логином")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_duplicate_courier(self, courier_credentials):
        # Используем те же данные, что и для первого курьера
        duplicate_data = courier_credentials.copy()
        response = create_courier(duplicate_data)

        assert response.status_code == 409, f"Ожидался код 409, получен {response.status_code}"
        assert ERROR_CREATE_COURIER_DUPLICATION_LOGIN_ALREADY_EXISTS in response.text
