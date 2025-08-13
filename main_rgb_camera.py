import cv2  # Библиотека OpenCV для работы с видео
import pytesseract  # Обертка Tesseract OCR
import tkinter as tk  # Библиотека Tkinter
from tkinter import filedialog, messagebox  # Компоненты для открытия файлов и вывода сообщений
from PIL import Image, ImageTk  # Работа с изображениями в Tkinter
import time  # Для управления задержками фиксации данных с видео

PATH_TESSERACT = ''
# Путь к исполняемому файлу Tesseract OCR
pytesseract.pytesseract.tesseract_cmd = PATH_TESSERACT


# Функция для распознавания текста с камеры в реальном времени
def recognize_from_camera():
    cap = cv2.VideoCapture(0)  # Подключение к камере
    if not cap.isOpened():
        messagebox.showerror("Ошибка", "Не удалось открыть камеру.")
        return

    while True:
        ret, frame = cap.read()  # Считывание кадра с камеры
        if not ret:
            break

        # Обработка изображения: серый фильтр, размытие, бинаризация
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)
        _, binary = cv2.threshold(blurred, 150, 255, cv2.THRESH_BINARY_INV)

        # Настройки Tesseract: чтение только цифр, OEM - алгоритм распознавания символов, PSM - вывод текста целиком
        config = r'--oem 3 --psm 6 -c tessedit_char_whitelist=0123456789'
        text = pytesseract.image_to_string(binary, config=config)  # Распознавание текста

        print("Распознанный текст:", text.strip())  # Вывод результат в консоль

        cv2.imshow('Камера (нажми Q для выхода)', frame)  # Отображаем оригинальное изображение
        if cv2.waitKey(1) & 0xFF == ord('q'):  # Выход по клавише Q
            break

        time.sleep(10)  # Задержка между распознаваниями (10 секунд)

    cap.release()  # Освобождаем камеру
    cv2.destroyAllWindows()  # Закрываем окна OpenCV


# Функция для распознавания текста с выбранного изображения
def recognize_from_image():
    filepath = filedialog.askopenfilename(
        filetypes=[("Изображения", "*.png *.jpg *.jpeg *.bmp")])  # Открываем диалог выбора файла
    if not filepath:
        return

    image = cv2.imread(filepath)  # Загружаем изображение
    if image is None:
        messagebox.showerror("Ошибка", "Не удалось загрузить изображение.")
        return

    # Предобработка изображения
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    _, binary = cv2.threshold(blurred, 150, 255, cv2.THRESH_BINARY_INV)

    # Конфигурация Tesseract: цифры и точка (например, для значений с плавающей точкой)
    config = r'--oem 3 --psm 6 -c tessedit_char_whitelist=0123456789.'
    text = pytesseract.image_to_string(binary, config=config)  # Распознавание текста
    result_text.set(f"Распознанное значение: \n {text.strip()}")  # Отображение результата в GUI
    # Преобразуем изображение для отображения в интерфейсе
    img_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    img_pil = Image.fromarray(img_rgb)
    img_tk = ImageTk.PhotoImage(img_pil.resize((500, 500)))  # Изменение размера
    image_label.config(image=img_tk)  # Отображение картинки
    image_label.image = img_tk  # Необходимая привязка для Tkinter


# Основной интерфейс приложения
if __name__ == '__main__':
    root = tk.Tk()  # Создание главного окна
    root.title("Система распознавания значений")  # Заголовок окна
    root.geometry("900x700")  # Размер окна
    root.resizable(False, False)  # Запрещаем изменение размера

    # Кнопка распознавания с камеры
    btn_camera = tk.Button(root, text="Распознать с камеры", font=("Arial", 12),
                           command=recognize_from_camera)
    btn_camera.pack(pady=10)

    # Кнопка распознавания с изображения
    btn_image = tk.Button(root, text="Распознать с изображения", font=("Arial", 12),
                          command=recognize_from_image)
    btn_image.pack(pady=10)

    # Кнопка выхода
    btn_exit = tk.Button(root, text="Выход", font=("Arial", 12), command=root.quit)
    btn_exit.pack(pady=10)

    # Поле для отображения результата
    result_text = tk.StringVar()
    result_label = tk.Label(root, textvariable=result_text, font=("Arial", 14), fg="green")
    result_label.pack(pady=10)

    # Метка для отображения изображения
    image_label = tk.Label(root)
    image_label.pack(pady=10)

    # Запуск главного цикла интерфейса
    root.mainloop()
