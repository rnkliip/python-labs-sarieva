"""
Модуль валидации данных о судне.
Содержит функции для проверки названия судна, габаритов и идентификатора члена экипажа.
Автор: Сариева Арина
Дата: 03.10.26
"""

import re

#допустимые диапазоны габаритов судна (в метрах)
MAX_LENGTH=500.0   #максимальная длина
MAX_WIDTH=100.0    #максимальная ширина
MAX_DRAFT=50.0     #максимальная осадка

#минимальная и максимальная длина названия судна
MIN_NAME_LENGTH=2
MAX_NAME_LENGTH=50


def validate_vessel_name(name):
    """
    Проверка названия судна.

    Название должно содержать от 2 до 50 символов и не содержать цифр.

    Параметры:
        name (str): название судна

    Возвращает:
        bool: True, если название корректно, иначе False
    """
    if not isinstance(name, str):
        return False
    if len(name) < MIN_NAME_LENGTH or len(name) > MAX_NAME_LENGTH:
        return False
    if any(ch.isdigit() for ch in name):
        return False
    return True


def validate_dimensions(length, width, draft):
    """
    Проверка габаритов судна.

    Параметры:
        length (float): длина судна (0–500 м)
        width (float): ширина судна (0–100 м)
        draft (float): осадка (0–50 м)

    Возвращает:
        tuple: (bool, str) — результат проверки и сообщение об ошибке
    """
    try:
        length = float(length)
        width = float(width)
        draft = float(draft)
    except (ValueError, TypeError):
        return False, "Габариты должны быть числами"

    if length < 0 or length > MAX_LENGTH:
        return False, f"Длина должна быть в диапазоне 0–{MAX_LENGTH} м"
    if width < 0 or width > MAX_WIDTH:
        return False, f"Ширина должна быть в диапазоне 0–{MAX_WIDTH} м"
    if draft < 0 or draft > MAX_DRAFT:
        return False, f"Осадка должна быть в диапазоне 0–{MAX_DRAFT} м"

    return True, "Габариты корректны"


def validate_crew_id(crew_id):
    """
    Проверка идентификатора члена экипажа.

    Формат: заглавная буква + 4 цифры (например, A1234).

    Параметры:
        crew_id (str): идентификатор члена экипажа

    Возвращает:
        bool: True, если идентификатор корректен, иначе False
    """
    if not isinstance(crew_id, str):
        return False
    return bool(re.fullmatch(r"[A-Z]\d{4}", crew_id))


#тестирование модуля при прямом запуске
if __name__ == "__main__":
    print("=== Тестирование vessel_validators ===")

    #тесты validate_vessel_name
    print(validate_vessel_name("Титаник"))        #True
    print(validate_vessel_name("A"))              #False(слишком короткое)
    print(validate_vessel_name("Судно123"))       #False(есть цифры)
    print(validate_vessel_name("Очень длинное название судна, превышающее лимит в пятьдесят символов"))  #False

    #тесты validate_dimensions
    print(validate_dimensions(100, 20, 5))        #(True, 'Габариты корректны')
    print(validate_dimensions(600, 20, 5))        #(False, 'Длина должна быть в диапазоне 0–500.0 м')
    print(validate_dimensions(100, 150, 5))       #(False, 'Ширина должна быть в диапазоне 0–100.0 м')
    print(validate_dimensions("abc", 20, 5))      #(False, 'Габариты должны быть числами')

    #тесты validate_crew_id
    print(validate_crew_id("A1234"))              #True
    print(validate_crew_id("a1234"))              #False (строчная буква)
    print(validate_crew_id("AB123"))              #False (две буквы)
    print(validate_crew_id("A12345"))             #False (5 цифр)
