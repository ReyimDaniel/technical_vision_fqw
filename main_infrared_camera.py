import time  # Для работы со временем и задержками
import requests  # Для выполнения HTTP-запросов
from requests.auth import HTTPDigestAuth  # Для авторизации HTTP Digest (используется IP-камерами)
import xml.etree.ElementTree as ET  # Для парсинга XML-ответа
import sys  # Для завершения программы при критических ошибках

# Параметры подключения к IP-камере
IP = ""  # IP-адрес камеры
USER = ""  # Имя пользователя для авторизации
PASSWORD = ""  # Пароль для авторизации
ISAPI_URL = f""  # URL для получения температурных данных

# Установленные пороги температуры (в градусах Цельсия)
LOW_THRESHOLD = 60  # Нижний порог
HIGH_THRESHOLD = 75  # Верхний порог


# Функция получения текущей температуры с камеры
def get_temperature():
    try:
        # Отправка GET-запроса с авторизацией
        response = requests.get(ISAPI_URL, auth=HTTPDigestAuth(USER, PASSWORD), timeout=5)
        if response.status_code == 200:
            # Если получен успешный ответ
            root = ET.fromstring(response.content)
            temp = root.findtext('.//temperature')  # Извлечение значения температуры из XML
            return float(temp)  # Преобразование строки в число
        else:
            # Если HTTP-ошибка
            print(f"Ошибка получения данных: {response.status_code}")
    except Exception as e:
        # Обработка любых других исключений
        print("Ошибка подключения:", e)
    return None  # Если не удалось получить температуру


# Функция записи температуры
def log_temperature(temp):
    with open("temperature_log.txt", "a") as f:
        f.write(f"{time.strftime('%Y–%m–%d %H:%M:%S')} — Температура: {temp}°C\n")


# Функция уведомления оператора при повышенной температуре
def notify_operator(temp):
    print(f"Уведомление: Повышенная температура {temp}°C")


# Функция аварийного завершения программы при критической температуре
def shutdown_system(temp):
    print(f"Критическая температура {temp}°C! Завершение работы.")
    sys.exit()  # Завершение выполнения скрипта


# Основная функция мониторинга температуры
def monitor_temperature():
    print("Система мониторинга температуры запущена.")
    while True:
        temp = get_temperature()  # Получение текущей температуры

        if temp is None:
            time.sleep(5)
            continue

        # Вывод текущей температуры в консоль
        print(f"[{time.strftime('%H:%M:%S')}] Температура: {temp}°C")

        # Действия в зависимости от уровня температуры
        if temp < LOW_THRESHOLD:
            log_temperature(temp)  # Просто записать в файл
        elif temp < HIGH_THRESHOLD:
            notify_operator(temp)  # Предупредить оператора
        else:
            shutdown_system(temp)  # Завершить программу при перегреве

        # Пауза между итерациями
        time.sleep(5)
