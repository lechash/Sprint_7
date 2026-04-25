import allure
from api import get_orders

@allure.feature("Получение списка заказов")
class TestOrdersList:

    @allure.story("Получение списка")
    @allure.title("В тело ответа возвращается список заказов")
    @allure.description("Проверяет, что API возвращает список заказов в формате, содержащем ключ 'orders'")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_orders_returns_list(self):
        # Проверка: в тело ответа возвращается список заказов
        response = get_orders()

        assert response.status_code == 200, f"Ожидался код 200, получен {response.status_code}"

        response_json = response.json()
        assert "orders" in response_json, "Ответ не содержит ключ 'orders'"
