class DataFrameReporter:
    def __init__(self, float_format='0.05f', percent_format='0.02%', include_all=False):
        self.float_format = float_format
        self.percent_format = percent_format
        self.include_all = include_all
    # Вывод заголовка, количества строк, столбцов и дубликатов    
    def show_report(self, df, title=None):
        if title:
            print(title)
        
        print('Количество столбцов:', df.shape[1])
        print('Количество строк:', df.shape[0])

        duplicates = df.duplicated().sum()
        print('Количество дубликатов:', duplicates)

        print('Доля дубликатов:', format(duplicates / df.shape[0], self.percent_format))
        # Вызов сводной статистики
        print(df.describe(include='all' if self.include_all else None))
        
        missing_count = df.isna().sum().sum()
        print('Количество пропусков:', missing_count)
        
        missing_ratio = df.isna().mean(axis=None)
        print('Доля пропусков:', format(missing_ratio, self.float_format))