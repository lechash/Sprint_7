import random
import string
from datetime import datetime, timedelta


def get_tomorrow_date() -> str:
    # Возвращает дату завтрашнего дня в формате ДД.ММ.ГГГГ."""
    tomorrow = datetime.now() + timedelta(days=1)
    return tomorrow.strftime("%d.%m.%Y")


def generate_random_string(length=10, include_digits=False, include_special=False):
    # Генерирует случайную строку заданной длины.    
    letters = string.ascii_lowercase
    if include_digits:
        letters += string.digits
    if include_special:
        letters += "!@#$%"
    return ''.join(random.choice(letters) for _ in range(length))

def create_unique_courier_data():
   # Создаёт уникальные данные курьера для тестирования.
    return {
        "login": generate_random_string(10),
        "password": generate_random_string(10),
        "firstName": generate_random_string(8)
    }
