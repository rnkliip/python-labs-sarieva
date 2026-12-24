#Лабораторная работа №6
#Вариант 3
#Автор: Сариева А.Р.

import hashlib  #модуль для вычисления хеш-сумм
import string   #нужен для списка специальных символов

#Задание 1
class Account:
    """
    Класс, представляющий учетную запись пользователя.
    """

    def __init__(self,login,failed_attempts=0):
        """
        Инициализация учетной записи.

        Параметры:
            login (str): Логин пользователя
            failed_attempts (int): Количество неудачных попыток входа (по умолчанию 0)
        """
        #Сохраняем логин и счетчик неудачных попыток в атрибуты объекта
        self.login=login
        self.failed_attempts=failed_attempts

    def login_failed(self):
        """
        Фиксирует неудачную попытку входа (увеличивает счетчик на 1).
        """
        #Увеличиваем счетчик неудачных попыток
        self.failed_attempts += 1
        print(f"[{self.login}] Неудачная попытка входа. Всего попыток: {self.failed_attempts}")

    def is_locked(self):
        """
        Проверка, заблокирована ли учетная запись.

        Возвращает:
            bool: True, если неудачных попыток больше 3, иначе False
        """
        #Запись блокируется, когда попыток строго больше 3
        return self.failed_attempts > 3

#Задание 2
class HashGenerator:
    """
    Класс для генерации хеш-сумм строк.
    """

    def generate_hash(self,text,algorithm="sha256"):
        """
        Вычисляет хеш-сумму строки выбранным алгоритмом.

        Параметры:
            text (str): Исходная строка
            algorithm (str): Название алгоритма (например,"sha256","md5","sha1")

        Возвращает:
            str: Хеш-сумма в шестнадцатеричном виде

        Исключения:
            ValueError: если алгоритм не поддерживается
        """
        #Приводим название алгоритма к нижнему регистру ("SHA256" -> "sha256")
        algorithm=algorithm.lower()

        #Проверяем, что алгоритм поддерживается модулем hashlib
        if algorithm not in hashlib.algorithms_available:
            raise ValueError(f"Алгоритм '{algorithm}' не поддерживается")

        #Создаем объект хеширования выбранным алгоритмом
        hash_object=hashlib.new(algorithm)

        #Хеш считается от байтов, поэтому кодируем строку в UTF-8
        hash_object.update(text.encode("utf-8"))

        #Возвращаем результат в виде шестнадцатеричной строки
        return hash_object.hexdigest()

#Задание 3
class SecurityPolicy:
    """
    Класс политики безопасности паролей.
    """

    def __init__(self,min_password_length,require_special_chars):
        """
        Инициализация политики безопасности.

        Параметры:
            min_password_length (int): Минимальная длина пароля
            require_special_chars (bool): Нужны ли специальные символы в пароле
        """
        #Сохраняем правила политики в атрибуты объекта
        self.min_password_length=min_password_length
        self.require_special_chars=require_special_chars

    def validate_password(self,password):
        """
        Проверка пароля на соответствие политике безопасности.

        Параметры:
            password (str): Проверяемый пароль

        Возвращает:
            tuple: (bool, str) - результат проверки и пояснение
        """
        #Правило 1: проверка минимальной длины
        if len(password) < self.min_password_length:
            return False, f"Пароль слишком короткий (минимум {self.min_password_length} символов)"

        #Правило 2: наличие хотя бы одного специального символа (если это требуется)
        if self.require_special_chars:
            has_special=any(ch in string.punctuation for ch in password)
            if not has_special:
                return False, "Пароль должен содержать хотя бы один специальный символ"

        #Все правила выполнены
        return True, "Пароль соответствует политике безопасности"


#Демонстрация работы
if __name__ == "__main__":
    print("ЛАБОРАТОРНАЯ РАБОТА 6")
    
#Задание 1
    print("\n Задание 1. Класс Account")
    acc=Account("admin")  #создаем учетную запись
    print(f"Учетная запись создана: {acc.login}. Заблокирована? {acc.is_locked()}")
    for _ in range(3):  #три неудачные попытки - блокировки еще нет
        acc.login_failed()
    print(f"После 3 попыток заблокирована? {acc.is_locked()}")
    acc.login_failed()  #четвертая попытка - превышен лимит
    print(f"После 4 попыток заблокирована? {acc.is_locked()}")

#Задание 2
    print("\n Задание 2. Класс HashGenerator")
    generator=HashGenerator()  #создаем генератор хешей
    text="password123"
    print(f"Строка: {text}")
    print(f"SHA-256: {generator.generate_hash(text,'sha256')}")
    print(f"MD5:     {generator.generate_hash(text,'md5')}")
    #Проверка обработки неверного алгоритма
    try:
        generator.generate_hash(text,"unknown_algo")
    except ValueError as error:
        print(f"Ошибка: {error}")

#Задание 3
    print("\n Задание 3. Класс SecurityPolicy")
    policy=SecurityPolicy(min_password_length=8,require_special_chars=True)
    #Проверяем несколько паролей: короткий, без спецсимвола и корректный
    for pwd in ["abc","password123","Str0ng_Pass!"]:
        ok, message=policy.validate_password(pwd)
        print(f"Пароль '{pwd}': {ok} - {message}")

