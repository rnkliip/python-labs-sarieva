"""
Основной файл программы проверки данных о судне.
Использует модули vessel_validators и date_utils для проверки корректности
данных о судне и срока действия сертификата.
Автор: Сариева Арина
Дата: 03.10.26
"""

import sys

#импорт собственных модулей
from modules import vessel_validators
from modules import date_utils


def read_input(prompt, default=None):
    """
    Чтение строки от пользователя с возможностью значения по умолчанию.

    Параметры:
        prompt (str): приглашение к вводу
        default (str | None): значение по умолчанию при пустом вводе

    Возвращает:
        str: введённая строка или значение по умолчанию
    """
    value=input(prompt).strip()
    if not value and default is not None:
        return default
    return value


def main():
    """Основная функция программы."""
    print("=" * 60)
    print("ПРОВЕРКА ДАННЫХ О СУДНЕ")
    print("=" * 60)

    #ввод данных о судне
    name = read_input("Введите название судна: ")
    length = read_input("Введите длину судна (м): ", default="0")
    width = read_input("Введите ширину судна (м): ", default="0")
    draft = read_input("Введите осадку судна (м): ", default="0")
    crew_id = read_input("Введите ID члена экипажа (A1234): ")
    cert_date = read_input("Введите дату окончания сертификата (ДД.ММ.ГГГГ): ")

    print("\n" + "=" * 60)
    print("РЕЗУЛЬТАТЫ ПРОВЕРКИ")
    print("=" * 60)

    #проверка названия судна
    name_ok = vessel_validators.validate_vessel_name(name)
    print(f"\nНазвание судна '{name}':")
    print(f"  Результат: {'КОРРЕКТНО' if name_ok else 'ОШИБКА'}")
    if not name_ok:
        print("  Причина: название должно содержать 2–50 символов и не содержать цифр")

    #проверка габаритов
    dims_ok, dims_msg = vessel_validators.validate_dimensions(length, width, draft)
    print(f"\nГабариты судна (ДxШxО = {length}x{width}x{draft}):")
    print(f"  Результат: {'КОРРЕКТНО' if dims_ok else 'ОШИБКА'}")
    print(f"  Сообщение: {dims_msg}")

    #проверка ID члена экипажа
    crew_ok = vessel_validators.validate_crew_id(crew_id)
    print(f"\nID члена экипажа '{crew_id}':")
    print(f"  Результат: {'КОРРЕКТНО' if crew_ok else 'ОШИБКА'}")
    if not crew_ok:
        print("  Причина: формат должен быть 'заглавная буква + 4 цифры'")

    #проверка срока действия сертификата
    cert_ok, cert_msg = date_utils.check_certificate_expiry(cert_date)
    print(f"\nСертификат (дата окончания: {cert_date}):")
    print(f"  Результат: {'ДЕЙСТВИТЕЛЕН' if cert_ok else 'НЕДЕЙСТВИТЕЛЕН'}")
    print(f"  Сообщение: {cert_msg}")

    #итоговый отчёт
    print("\n" + "=" * 60)
    print("ИТОГОВЫЙ ОТЧЁТ")
    print("=" * 60)

    all_ok = name_ok and dims_ok and crew_ok and cert_ok
    if all_ok:
        print("Все проверки пройдены успешно. Судно готово к эксплуатации.")
    else:
        print("Обнаружены ошибки в данных. Требуется исправление:")
        if not name_ok:
            print("  - некорректное название судна")
        if not dims_ok:
            print("  - некорректные габариты судна")
        if not crew_ok:
            print("  - некорректный ID члена экипажа")
        if not cert_ok:
            print("  - недействительный сертификат")

    print("=" * 60)


if __name__ == "__main__":
    main()
