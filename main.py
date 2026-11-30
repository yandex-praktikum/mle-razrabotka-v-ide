import pandas as pd
from src.reporter import DataFrameReporter

def main():
    # Загружаем данные
    df = pd.read_csv('data/payments.csv')
    
    # Инициализируем репортер
    reporter = DataFrameReporter()
    
    # Выводим отчет
    reporter.show_report(df, title='Отчет по данным payments.csv')

if __name__ == '__main__':
    main()