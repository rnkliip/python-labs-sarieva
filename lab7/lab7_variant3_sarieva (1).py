#Лабораторная работа 7
#Вариант 3
#Автор: Сариева А.Р.
import hashlib  #модуль для вычисления хеш-сумм
import json     #модуль для работы с форматом JSON
import os       #модуль для работы с папками и путями
from datetime import datetime  #для получения текущего времени


class Account:
    """
    Базовый класс учетной записи.
    """

    def __init__(self, login, is_active=True):
        """
        Инициализация учетной записи.

        Параметры:
            login (str): Логин пользователя
            is_active (bool): Активна ли учетная запись (по умолчанию True)
        """
        #Сохраняем логин и статус активности в атрибуты объекта
        self.login=login
        self.is_active=is_active

    def try_login(self):
        """
        Попытка входа в систему.

        Возвращает:
            str: Результат попытки входа
        """
        #Если учетная запись активна - вход разрешен
        if self.is_active:
            return f"[{self.login}] Доступ разрешен. Вход выполнен."
        #Иначе - отказ в доступе
        return f"[{self.login}] Доступ запрещен."


class BlockedAccount(Account):
    """
    Дочерний класс: заблокированная учетная запись.
    """

    def __init__(self, login):
        """
        Инициализация заблокированной учетной записи.

        Параметры:
            login (str): Логин пользователя
        """
        #Вызываем конструктор родителя и сразу ставим is_active=False
        super().__init__(login, is_active=False)

    def try_login(self):
        """
        Переопределенный метод: всегда возвращает отказ в доступе.

        Возвращает:
            str: Сообщение об отказе в доступе
        """
        #Независимо от состояния объекта доступ всегда запрещен
        return f"[{self.login}] Отказ в доступе: учетная запись заблокирована."


class HashGenerator:
    """
    Базовый класс генератора хешей.
    """

    def generate(self, data):
        """
        Генерация хеша. В базовом классе не реализована.

        Параметры:
            data (str): Исходная строка

        Исключения:
            NotImplementedError: метод должен быть переопределен в дочернем классе
        """
        #Базовый класс не знает алгоритма, поэтому сообщаем об этом ошибкой
        raise NotImplementedError("Метод generate() должен быть переопределен в дочернем классе")


class SHA256Generator(HashGenerator):
    """
    Дочерний класс: генератор хешей по алгоритму SHA-256.
    """

    def generate(self, data):
        """
        Переопределенный метод: вычисляет SHA-256 хеш строки.

        Параметры:
            data (str): Исходная строка

        Возвращает:
            str: Хеш-сумма в шестнадцатеричном виде (64 символа)
        """
        #Кодируем строку в байты (UTF-8), так как hashlib работает с байтами
        data_bytes=data.encode("utf-8")
        #Вычисляем хеш алгоритмом SHA-256 и возвращаем его в виде hex-строки
        return hashlib.sha256(data_bytes).hexdigest()


def save_incident_report(report_data, filename):
    """
    Сохраняет данные об инциденте в JSON-файл.

    Параметры:
        report_data (dict): Словарь с полями severity, description, timestamp
        filename (str): Имя (путь) JSON-файла

    Возвращает:
        bool: True, если сохранение прошло успешно, иначе False
    """
    try:
        #Если файл лежит в папке (например, data/...), создаем ее при необходимости
        folder=os.path.dirname(filename)
        if folder:
            os.makedirs(folder, exist_ok=True)

        #Открываем файл на запись в UTF-8 и сохраняем словарь в JSON
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(report_data, file, indent=4, ensure_ascii=False)
        print(f"Отчет об инциденте сохранен в {filename}")
        return True
    except PermissionError:
        #Нет прав на запись в файл или папку
        print(f"Ошибка: нет прав на запись в файл {filename}.")
    except OSError as e:
        #Прочие ошибки файловой системы (неверный путь, диск и т.д.)
        print(f"Ошибка записи файла: {e}")
    except TypeError as e:
        #В словаре есть данные, которые JSON сохранить не может
        print(f"Ошибка: данные нельзя сохранить в JSON: {e}")
    return False


def load_incident_report(filename):
    """
    Читает отчет об инциденте из JSON-файла.

    Параметры:
        filename (str): Имя (путь) JSON-файла

    Возвращает:
        dict | None: Словарь с данными отчета или None при ошибке
    """
    try:
        #Открываем файл на чтение в UTF-8 и загружаем данные
        with open(filename, "r", encoding="utf-8") as file:
            data=json.load(file)
        print("Загруженный отчет об инциденте:")
        #Выводим каждое поле отчета на отдельной строке
        for key, value in data.items():
            print(f"  {key}: {value}")
        return data
    except FileNotFoundError:
        print(f"Файл {filename} не найден.")
    except PermissionError:
        print(f"Ошибка: нет прав на чтение файла {filename}.")
    except json.JSONDecodeError:
        print(f"Ошибка: файл {filename} содержит некорректный JSON.")
    return None


#Демонстрация работы
if __name__ == "__main__":
    print("ЛАБОРАТОРНАЯ РАБОТА 7. ДЕМОНСТРАЦИЯ")

    #Задание 1
    print("\n Задание 1")
    normal=Account("ivanov")                 #обычная активная запись
    blocked=BlockedAccount("hacker")         #заблокированная запись
    print(f"is_active у обычной записи: {normal.is_active}")
    print(f"is_active у заблокированной записи: {blocked.is_active}")
    #Полиморфизм: один и тот же метод, разное поведение
    for acc in [normal, blocked]:
        print(acc.try_login())

    #Задание 2
    print("\n Задание 2")
    base=HashGenerator()
    #Базовый класс алгоритм не реализует - ловим ошибку
    try:
        base.generate("test")
    except NotImplementedError as error:
        print(f"HashGenerator: {error}")
    sha=SHA256Generator()
    print(f"SHA-256 от 'password123': {sha.generate('password123')}")
    print(f"SHA-256 от пустой строки: {sha.generate('')}")

    #Задание 3
    print("\n Задание 3")
    report={
        "severity": 9,
        "description": "Обнаружена попытка несанкционированного доступа к АИС судна",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    #Сохраняем отчет в папку data (она создастся автоматически)
    save_incident_report(report, "data/incident_report.json")
    #Читаем файл обратно
    load_incident_report("data/incident_report.json")
    #Проверка обработки ошибок: файла не существует
    load_incident_report("data/no_such_file.json")
    #Проверка обработки ошибок записи: вместо файла указана папка
    save_incident_report(report, "data")
