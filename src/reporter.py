import pandas as pd

class DataFrameReporter:
    def __init__(self, float_format='0.05f', percent_format='0.02%', include_all=False):
        self.float_format = float_format
        self.percent_format = percent_format
        self.include_all = include_all

    def show_report(self, df, title=None):
        if title:
            print(title)
        
        print('Количество столбцов:', df.shape[1])
        print('Количество строк:', df.shape[0])

        duplicates = df.duplicated().sum()
        print('Количество дубликатов:', duplicates)

        print('Доля дубликатов:', format(duplicates / df.shape[0], self.percent_format))

        print(df.describe(include='all' if self.include_all else None))
        
        total_missing = df.isna().sum().sum()
        print('Количество пропусков:', total_missing)
        
        total_cells = df.shape[0] * df.shape[1]
        missing_share = total_missing / total_cells if total_cells > 0 else 0
        print('Доля пропусков:', format(missing_share, self.float_format))