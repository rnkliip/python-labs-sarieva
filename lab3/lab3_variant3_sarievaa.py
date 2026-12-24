#Лабораторная работа №3
#Вариант 3
#Автор: Сариева А.Р.

import os
import secrets
import string
import tempfile
from datetime import datetime,timedelta

#Задание 1
def check_license_expiry(license_file):
    """
    проверка срока действия лицензии
    Параметры:
        license_file (str): путь к файлу с датой окончания лицензии в формате "DD.MM.YYYY")   
    Возвращает:
        int | None: количество оставшихся дней (отрицательное, если лицензия просрочена) или None, если проверить не удалось
    """
    #Проверяем, что файл существует
    if not os.path.isfile(license_file):
        print(f"ОШИБКА: файл '{license_file}' не найден")
        return None
    try:
        #Читаем первую строку файла и убираем пробелы и переводы строк
        with open(license_file,"r",encoding="utf-8") as file:
            date_str=file.readline().strip()
        #Преобразуем строку в дату
        expiry_date=datetime.strptime(date_str,"%d.%m.%Y").date()
    except ValueError:
        print("ОШИБКА: неверный формат даты. Используйте ДД.ММ.ГГГГ")
        return None
    except OSError as error:
        print(f"ОШИБКА чтения файла: {error}")
        return None
    #Сравниваем только даты (без времени), чтобы счёт дней был точным
    today=datetime.now().date()
    days_left=(expiry_date - today).days
    #Выводим результат в зависимости от оставшегося срока
    if days_left < 0:
        print(f"ПРЕДУПРЕЖДЕНИЕ: лицензия ПРОСРОЧЕНА на {abs(days_left)} дней")
    elif days_left <=30:
        print(f"ПРЕДУПРЕЖДЕНИЕ: лицензия истекает через {days_left} дней")
    else:
        print(f"Лицензия действительна (осталось {days_left} дней)")
    return days_left


#Задание 2
def get_folder_size(directory):
    """
    Рекурсивно вычисляет размер папки в байтах.
    Параметры:
        directory (str): путь к папке
    Возвращает:
        int: суммарный размер всех файлов в байтах
        (0,если папка не найдена)
    """
    #Если папки нет, возвращаем 0
    if not os.path.isdir(directory):
        print(f"ОШИБКА: папка '{directory}' не найдена")
        return 0
    total_size=0
    #os.walk рекурсивно обходит все подкаталоги
    for root, dirs, files in os.walk(directory):
        for name in files:
            filepath=os.path.join(root,name)
            #Символические ссылки пропускаем, чтобы не считать дважды
            if os.path.islink(filepath):
                continue
            try:
                total_size += os.path.getsize(filepath)
            except OSError:
                #Файл недоступен или удалён во время обхода
                continue
    return total_size


#Задание 3
def generate_temp_password():
    """
    Генерирует временный пароль из 8 символов: 4 буквы(в случайном регистре) и 4 цифры, перемешанные в случайном порядке.
    Используется криптостойкий модуль secrets.
    Возвращает:
        str: временный пароль длиной 8 символов
    """
    #4 случайные буквы (латиница, строчные и заглавные вместе)
    letters=[secrets.choice(string.ascii_letters) for _ in range(4)]
    #4 случайные цифры
    digits=[secrets.choice(string.digits) for _ in range(4)]
    #Объединяем и криптостойко перемешиваем
    chars=letters+digits
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)

#Демонстрация работы
def format_size(size_bytes):
    """
    Переводит размер в байтах в человекочитаемый формат (вспомогательная).
    Параметры:
        size_bytes (int): размер в байтах
    Возвращает:
        str: строка вида "1.50 КБ"
    """
    if size_bytes < 1024:
        return f"{size_bytes} Б"
    if size_bytes < 1024 ** 2:
        return f"{size_bytes / 1024:.2f} КБ"
    if size_bytes < 1024 ** 3:
        return f"{size_bytes / 1024 ** 2:.2f} МБ"
    return f"{size_bytes / 1024 ** 3:.2f} ГБ"

if __name__ == "__main__":
    print("=" * 60)
    print("ДЕМОНСТРАЦИЯ РАБОТЫ (ВАРИАНТ 3)")
    print("=" * 60)
    
    #Задание 1
    print("\n---Задание 1.Проверка срока лицензии---")
    today=datetime.now()
    #Даты для теста считаем от сегодняшнего дня, чтобы демо всегда работало
    test_cases={
        "Действующая": (today+timedelta(days=200)).strftime("%d.%m.%Y"),
        "Истекает скоро": (today+timedelta(days=10)).strftime("%d.%m.%Y"),
        "Просрочена": (today-timedelta(days=15)).strftime("%d.%m.%Y"),
        "Неверный формат": "2025-31-02",
    }
    #Временная папка, где создаём тестовые файлы лицензий
    with tempfile.TemporaryDirectory() as tmp_dir:
        for title, date_value in test_cases.items():
            path = os.path.join(tmp_dir, "license.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(date_value + "\n")
            print(f"[{title}] дата в файле: {date_value}")
        #Проверка несуществующего файла
        print("[Файл отсутствует]")
        check_license_expiry(os.path.join(tmp_dir, "no_such_file.txt"))
        #Задание 2
        print("\n---Задание 2.Размер папки---")
        #Создаём тестовую структуру: файл в корне и файл в подпапке
        sub_dir = os.path.join(tmp_dir,"subdir")
        os.makedirs(sub_dir,exist_ok=True)
        with open(os.path.join(tmp_dir,"a.bin"), "wb") as f:
            f.write(b"x" * 1000)
        with open(os.path.join(sub_dir,"b.bin"), "wb") as f:
            f.write(b"y" * 2000)
        #В папке три файла: license.txt (11 байт), a.bin и b.bin
        size = get_folder_size(tmp_dir)
        print(f"Размер тестовой папки: {size} байт ({format_size(size)})")
        #Несуществующая папка
        print(f"Размер несуществующей папки: "
              f"{get_folder_size(os.path.join(tmp_dir,'nope'))}")
    #Размер текущей папки
    current_size=get_folder_size(".")
    print(f"Размер текущей папки: {current_size} байт "
          f"({format_size(current_size)})")
    #Задание 3
    print("\n---Задание 3.Временный пароль---")
    for i in range(1, 6):
        print(f"Пароль {i}: {generate_temp_password()}")
