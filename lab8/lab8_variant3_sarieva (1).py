#Лабораторнаяя работа №8
#Вариант 3
#Автор: Сариева А.Р.

import hashlib  #модуль для вычисления хеш-сумм
import hmac     #безопасное сравнение хешей (защита от атак по времени)
import os       #работа с папками и путями
import socket   #работа с сетевыми соединениями


def calculate_hash_from_string_list(strings, algorithm="sha256"):
    """
    Объединяет список строк через пробел и вычисляет их общий хеш.

    Параметры:
        strings (list): Список строк
        algorithm (str): Алгоритм хеширования (по умолчанию "sha256")

    Возвращает:
        str | None: Хеш в шестнадцатеричном виде или None при ошибке
    """
    try:
        #Проверяем, что передан именно список
        if not isinstance(strings, list):
            raise TypeError("ожидался список строк")

        #Проверяем, что все элементы списка - строки
        for item in strings:
            if not isinstance(item, str):
                raise TypeError(f"элемент {item!r} не является строкой")

        #Объединяем строки через пробел
        joined_text=" ".join(strings)

        #Создаем объект хеширования нужного алгоритма
        hasher=hashlib.new(algorithm)

        #Хешируем байты строки (кодировка UTF-8)
        hasher.update(joined_text.encode("utf-8"))

        #Возвращаем хеш в виде hex-строки
        return hasher.hexdigest()
    except TypeError as e:
        print(f"Ошибка типа данных: {e}.")
        return None
    except ValueError:
        #hashlib.new() выбрасывает ValueError для неизвестного алгоритма
        print(f"Ошибка: неподдерживаемый алгоритм {algorithm}.")
        return None


def is_local_port_open(port):
    """
    Проверяет, открыт ли TCP-порт на локальном компьютере (127.0.0.1).

    Параметры:
        port (int): Номер порта (1-65535)

    Возвращает:
        bool: True, если порт открыт (служба запущена), иначе False
    """
    #Создаем TCP-сокет
    sock=socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # Таймаут, чтобы программа не ждала бесконечно
    sock.settimeout(1)
    try:
        #connect_ex возвращает 0, если соединение установлено
        result=sock.connect_ex(("127.0.0.1", port))
        return result == 0
    except socket.gaierror:
        #Ошибка разрешения имени хоста
        print("Ошибка: не удалось разрешить адрес хоста.")
        return False
    except socket.timeout:
        #Превышено время ожидания
        print(f"Ошибка: превышено время ожидания порта {port}.")
        return False
    except (OverflowError, TypeError):
        #Порт вне диапазона 0-65535 или передан не число
        print(f"Ошибка: некорректный номер порта {port!r}.")
        return False
    except OSError as e:
        #Все остальные сетевые ошибки
        print(f"Сетевая ошибка: {e}")
        return False
    finally:
        #Сокет всегда закрываем, чтобы освободить ресурсы
        sock.close()


def save_and_verify_hash(filepath, output_file):
    """
    Вычисляет SHA-256 хеш файла, сохраняет его в текстовый файл вместе с
    именем исходного файла, а затем проверяет корректность записи.

    Параметры:
        filepath (str): Путь к исходному файлу
        output_file (str): Путь к текстовому файлу для сохранения хеша

    Возвращает:
        bool: True, если хеш записан и прочитан корректно, иначе False
    """
    try:
        #1.Вычисляем хеш файла блоками по 4096 байт (бинарный режим "rb")
        hasher=hashlib.sha256()
        with open(filepath, "rb") as f:
            for block in iter(lambda: f.read(4096), b""):
                hasher.update(block)
        file_hash=hasher.hexdigest()

        #2.Сохраняем хеш и имя файла в формате "<хеш> <имя файла>"
        with open(output_file, "w", encoding="utf-8") as out:
            out.write(f"{file_hash} {os.path.basename(filepath)}\n")
        print(f"Хеш сохранен в {output_file}")

        #3.Читаем записанную строку обратно и сравниваем с исходным хешем
        with open(output_file, "r", encoding="utf-8") as check:
            saved_hash=check.readline().split()[0]
            #compare_digest - безопасное сравнение строк
        if hmac.compare_digest(saved_hash, file_hash):
            print("[+] Проверка пройдена: хеш записан корректно.")
            return True
        print("[-] Проверка не пройдена: записанный хеш не совпадает.")
        return False
    except FileNotFoundError:
        print(f"Ошибка: файл {filepath} не найден.")
        return False
    except PermissionError:
        print("Ошибка: нет прав на чтение или запись файла.")
        return False
    except IndexError:
        #В файле с хешем не оказалось данных
        print("Ошибка: файл с хешем пуст или поврежден.")
        return False
    except OSError as e:
        print(f"Ошибка ввода-вывода: {e}")
        return False


#Демонстрация работы
if __name__ == "__main__":
    print("ЛАБОРАТОРНАЯ РАБОТА 8. ДЕМОНСТРАЦИЯ")

    #Задание 1
    print("\n Задание 1. Хеш списка строк")
    words=["Судно", "вошло", "в", "порт"]
    print(f"SHA-256: {calculate_hash_from_string_list(words)}")
    print(f"MD5:     {calculate_hash_from_string_list(words, 'md5')}")
    #Проверка ошибок: передан не список и неизвестный алгоритм
    print(calculate_hash_from_string_list("это строка, а не список"))
    print(calculate_hash_from_string_list(words, "no_such_algo"))

    #Задание 2
    print("\n Задание 2. Проверка локального порта")
    #Поднимаем тестовый "сервер" на свободном порту, чтобы был открытый порт
    server=socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        server.bind(("127.0.0.1", 0))  #порт 0 - система выберет свободный
        server.listen(1)
        test_port=server.getsockname()[1]
        print(f"Порт {test_port} (тестовая служба запущена): "
              f"{is_local_port_open(test_port)}")
    finally:
        server.close()  #останавливаем тестовый сервер
    #После закрытия сервера этот же порт должен быть закрыт
    print(f"Порт {test_port} (служба остановлена): {is_local_port_open(test_port)}")
    #Некорректный порт
    print(f"Порт 99999: {is_local_port_open(99999)}")

    #Задание 3
    print("\n Задание 3. Сохранение и проверка хеша файла")
    os.makedirs("data", exist_ok=True)  #папка для тестовых файлов
    test_file=os.path.join("data", "test_config.txt")
    with open(test_file, "w", encoding="utf-8") as f:
        f.write("system=secure\nencryption=aes-256\n")
    hash_file=os.path.join("data", "hash_result.txt")
    print(f"Результат: {save_and_verify_hash(test_file, hash_file)}")
    #Показываем, что записано в файл с хешем
    with open(hash_file, "r", encoding="utf-8") as f:
        print(f"Содержимое {hash_file}: {f.read().strip()}")
    #Проверка ошибки: исходного файла не существует
    print(f"Результат: {save_and_verify_hash('data/no_such_file.txt', hash_file)}")
