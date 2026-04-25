import pytest
import allure
from api import create_order
from data import OrderTestData

@allure.feature("Создание заказа")
class TestOrderCreation:

    @allure.story("Варианты указания цвета")
    @allure.title("Можно создать заказ с разными вариантами цвета")
    @allure.description(
        "Проверяет создание заказа с разными вариантами указания цвета: "
        "только BLACK, только GREY, оба цвета одновременно, без указания цвета"
    )
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.parametrize('color', (['BLACK'], ['GREY'], ['BLACK', 'GREY'], None))
    def test_order_with_different_colors(self, color):
        order_info = OrderTestData.get_valid_order_data(color)
        response = create_order(order_info)

        assert response.status_code == 201, f"Ожидался код 201, получен {response.status_code}"
        response_json = response.json()
        assert "track" in response_json, "Ответ не содержит поле 'track'"
