from helpers import get_tomorrow_date, generate_random_string


class CourierTestData:
    # Класс для генерации тестовых данных курьера
    
    @staticmethod
    def get_valid_courier_data():
        # Валидные данные для создания курьера
        return {
            "login": generate_random_string(10),
            "password": generate_random_string(10),
            "firstName": generate_random_string(10)
        }
    
    @staticmethod
    def get_courier_data_missing_field(field_to_remove):
        # Данные курьера с удалённым обязательным полем
        data = CourierTestData.get_valid_courier_data()
        if field_to_remove in data:
            del data[field_to_remove]
        return data
    
    @staticmethod
    def get_courier_with_existing_login(login):
        # Данные курьера с указанным логином (для теста дубликата)
        return {
            "login": login,
            "password": generate_random_string(10),
            "firstName": generate_random_string(10)
        }


class LoginTestData:
    # Класс для тестовых данных авторизации
    
    @staticmethod
    def get_valid_login_data(login, password):
        # Валидные данные для входа
        return {
            "login": login,
            "password": password
        }
    
    @staticmethod
    def get_login_data_missing_field(field_to_remove, login="test", password="test"):
        # Данные для входа с удалённым полем
        data = {"login": login, "password": password}
        if field_to_remove in data:
            del data[field_to_remove]
        return data
    
    @staticmethod
    def get_incorrect_credentials():
        # Неверные учётные данные
        return {
            "login": generate_random_string(10),
            "password": generate_random_string(10)
        }


class OrderTestData:
    # Класс для генерации тестовых данных для заказа

    @staticmethod
    def get_valid_order_data(color=None):
        # Валидные данные для создания заказа
        data = {
            "name": "Ольга",
            "surname": "Тестовая",
            "address": "Вернадского, д.10, кв.100",
            "metro": "Университет",
            "phone": "+79990001234",
            "date": get_tomorrow_date(),
            "rent": 2,
            "comment": "Оставьте у двери"
        }
    
        if color is not None:
            data["color"] = color
        return data


# Константы
ORDER_COLORS = ["BLACK", "GREY"]

# Сообщения об ошибках
ERROR_CREATE_COURIER_DUPLICATION_LOGIN_ALREADY_EXISTS = "Этот логин уже используется. Попробуйте другой."
ERROR_CREATE_COURIER_INSUFFICIENT_REGISTRATION_DATA = "Недостаточно данных для создания учетной записи"
ERROR_ACCOUNT_NOT_FOUND = "Учетная запись не найдена"
ERROR_INSUFFICIENT_LOGIN_DATA = "Недостаточно данных для входа"