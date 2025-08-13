import matplotlib.pyplot as plt  # Библиотека для построения графиков
import pandas as pd  # Библиотека для работы с таблицами
from statsmodels.tsa.arima.model import ARIMA  # ARIMA модели из библиотеки statsmodels


def get_time_series(excel_file):
    # Загрузка временного ряда из Excel-файла
    df = pd.read_excel(excel_file)

    # Создание временного индекса — ежемесячные даты
    df['Дата'] = pd.date_range(start='2020-01', periods=len(df), freq='M')
    # Установка колонки "Дата" в качестве индекса
    df.set_index('Дата', inplace=True)

    # Построение и обучение модели ARIMA с параметрами (p=2, d=1, q=2)
    # p — количество лагов
    # d — порядок дифференцирования
    # q — порядок скользящего среднего
    model = ARIMA(df['value'], order=(2, 1, 2))
    model_fit = model.fit()

    # Прогноз на 8 шагов вперёд
    forecast_horizon = 8
    forecast = model_fit.forecast(steps=forecast_horizon)

    # Создание дат для будущих точек прогноза
    future_index = pd.date_range(df.index[-1] + pd.DateOffset(months=1), periods=forecast_horizon, freq='M')

    # Построение графика
    plt.figure(figsize=(12, 6))  # Размер графика
    plt.plot(df.index, df['value'], label='Исходные данные')  # Исходные данные
    plt.plot(future_index, forecast, label='Прогноз', color='red')  # Прогнозируемые значения
    plt.title('Прогноз временного ряда')  # Заголовок
    plt.xlabel('Дата')  # Подпись оси X
    plt.ylabel('Значение')  # Подпись оси Y
    plt.grid(True)  # Сетка на графике
    plt.legend()  # Легенда
    plt.xticks(rotation=45)  # Поворот подписей дат для читаемости
    plt.tight_layout()  # Автоматическая корректировка отступов
    plt.show()  # Отображение графика
