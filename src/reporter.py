class DataFrameReporter:
    def __init__(self, float_format='0.05f', percent_format='0.02%', include_all=False):
        self.float_format = float_format
        self.percent_format = percent_format
        self.include_all = include_all
    def show_report(self, df, title=None):
        if title is not None:
            print(title)

        columns_count = df.shape[1]
        rows_count = df.shape[0]
        duplicates_count = df.duplicated().sum()
        duplicates_share = duplicates_count / rows_count if rows_count else 0.0

        print(f'Количество столбцов: {columns_count}')
        print(f'Количество строк: {rows_count}')
        print(f'Количество дубликатов: {duplicates_count}')
        print(f'Доля дубликатов: {format(duplicates_share, self.percent_format)}')
        if self.include_all:
            print(df.describe(include='all'))
        else:
            print(df.describe())

        missing_count = df.isna().sum().sum()
        print('Количество пропусков:', missing_count)

        total_cells = df.shape[0] * df.shape[1]
        missing_share = missing_count / total_cells if total_cells else 0.0
        print('Доля пропусков:', format(missing_share, self.float_format))