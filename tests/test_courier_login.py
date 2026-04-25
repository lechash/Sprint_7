import pytest
import allure
from api import login_courier
from data import LoginTestData, ERROR_ACCOUNT_NOT_FOUND, ERROR_INSUFFICIENT_LOGIN_DATA

@allure.feature("Авторизация курьера")
class TestCourierLogin:

    @allure.story("Успешная авторизация")
    @allure.title("Курьер может авторизоваться")
    @allure.description("Проверяет успешную авторизацию курьера с валидными учётными данными")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_courier_success(self, courier_credentials):
        login_data = LoginTestData.get_valid_login_data(
            courier_credentials["login"],
            courier_credentials["password"]
        )
        response = login_courier(login_data)
        assert response.status_code == 200
        assert "id" in response.json()

    @allure.story("Обработка ошибок авторизации")
    @allure.title("Ошибка при неверном логине")
    @allure.description("Проверяет, что система возвращает ошибку при попытке авторизации с неверным логином")
    @allure.severity(allure.severity_level.MINOR)
    def test_login_incorrect_login(self, courier_credentials):
        invalid_login = {"login": "invalid", "password": courier_credentials["password"]}
        response = login_courier(invalid_login)
        assert response.status_code == 404
        assert ERROR_ACCOUNT_NOT_FOUND in response.text

    @allure.story("Обработка ошибок авторизации")
    @allure.title("Ошибка при неверном пароле")
    @allure.description("Проверяет, что система возвращает ошибку при попытке авторизации с неверным паролем")
    @allure.severity(allure.severity_level.MINOR)
    def test_login_incorrect_password(self, courier_credentials):
        invalid_password = {"login": courier_credentials["login"], "password": "invalid"}
        response = login_courier(invalid_password)
        assert response.status_code == 404
        assert ERROR_ACCOUNT_NOT_FOUND in response.text

    @allure.story("Валидация полей")
    @allure.title("Ошибка при пустом логине")
    @allure.description("Проверяет обработку ошибки при попытке авторизации с пустым полем логина")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_empty_login(self):
        empty_login = {"login": "", "password": "test"}
        response = login_courier(empty_login)
        assert response.status_code == 400
        assert ERROR_INSUFFICIENT_LOGIN_DATA in response.text
