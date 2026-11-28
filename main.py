import pandas as pd

from src.reporter import DataFrameReporter


def main():
    # Загружаем данные из папки data/
    data = pd.read_csv('data/payments.csv')

    # Инициализируем объект класса с настройками по умолчанию
    reporter = DataFrameReporter()

    # Запускаем создание отчёта
    reporter.show_report(data, title='Отчёт по данным')


if __name__ == '__main__':
    main()