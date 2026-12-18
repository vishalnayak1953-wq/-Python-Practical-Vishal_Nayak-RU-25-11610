# Name: Vishal Nayak
# ERP ID / Identifier: RU-25-11610
# Unit: 5
# Question Number: 5.1 - End-to-End Sales Data Cleaning & Aggregation

from pathlib import Path
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / 'sales_data.csv'
CLEAN_FILE = BASE_DIR / 'cleaned_sales_data.csv'
SUMMARY_FILE = BASE_DIR / 'sales_summary.csv'


def create_sample_data():
    records = [
        [1001, '2026-12-01', 'North', 'Electronics', 'Keyboard', 2, 850],
        [1002, '2026-12-01', 'South', 'Stationery', 'Notebook', 5, 60],
        [1003, '2026-12-02', 'East', 'Electronics', 'Mouse', 3, 450],
        [1004, '2026-12-02', 'West', 'Accessories', 'Backpack', 1, 1250],
        [1005, '2026-12-03', 'North', 'Stationery', 'Pen Pack', 4, 100],
        [1006, '2026-12-03', 'South', 'Electronics', 'USB Drive', None, 650],
        [1007, '2026-12-04', 'East', 'Accessories', 'Bottle', 2, None],
        [1008, '2026-12-04', 'West', 'Electronics', 'Headphones', 1, 1800],
        [1009, '2026-12-05', None, 'Stationery', 'File Folder', 6, 45],
        [1010, '2026-12-05', 'South', None, 'Desk Lamp', 2, 700],
        [1011, '2026-12-06', 'East', 'Electronics', 'Webcam', 1, 2200],
        [1012, '2026-12-06', 'West', 'Accessories', 'Wallet', 3, 500],
        [1013, '2026-12-07', 'North', 'Electronics', 'Keyboard', 1, 850],
        [1014, '2026-12-07', 'South', 'Stationery', 'Marker Set', 2, 180],
        [1015, '2026-12-08', 'East', 'Accessories', 'Backpack', 2, 1250],
        [1001, '2026-12-01', 'North', 'Electronics', 'Keyboard', 2, 850],  # Duplicate row 1
        [1004, '2026-12-02', 'West', 'Accessories', 'Backpack', 1, 1250],  # Duplicate row 2
    ]
    columns = ['Order_ID', 'Date', 'Region', 'Category', 'Product', 'Units_Sold', 'Unit_Price']
    pd.DataFrame(records, columns=columns).to_csv(INPUT_FILE, index=False)


def main():
    create_sample_data()
    df = pd.read_csv(INPUT_FILE)
    print('Original data shape:', df.shape)
    print('\nMissing values before cleaning:\n', df.isna().sum())
    print('Duplicate rows before cleaning:', df.duplicated().sum())

    df = df.drop_duplicates().copy()

    # Impute numeric columns with their median and text columns with their mode.
    for column in ['Units_Sold', 'Unit_Price']:
        df[column] = df[column].fillna(df[column].median())
    for column in ['Region', 'Category', 'Product']:
        df[column] = df[column].fillna(df[column].mode().iloc[0])
    df['Date'] = df['Date'].fillna(df['Date'].mode().iloc[0])

    # Series arithmetic aligns values by their index labels.
    units_series = pd.Series(df['Units_Sold'].to_numpy(), index=df.index)
    price_series = pd.Series(df['Unit_Price'].to_numpy(), index=df.index)
    df['Total_Sales'] = units_series * price_series

    print('\nCleaned data using loc (first five rows):\n', df.loc[:, ['Order_ID', 'Region', 'Total_Sales']].head())
    print('\nCleaned data using iloc (first three rows):\n', df.iloc[:3, :])

    summary = df.groupby(['Region', 'Category']).agg(
        total_sales=('Total_Sales', 'sum'),
        average_sales=('Total_Sales', 'mean'),
        transaction_count=('Order_ID', 'count'),
    ).reset_index()

    df.to_csv(CLEAN_FILE, index=False)
    summary.to_csv(SUMMARY_FILE, index=False)

    print('\nGrouped summary by Region and Category:\n', summary.to_string(index=False))
    print('\nDescriptive statistics:\n', df[['Units_Sold', 'Unit_Price', 'Total_Sales']].describe())
    print(f'\nSaved cleaned data to {CLEAN_FILE.name}')
    print(f'Saved grouped summary to {SUMMARY_FILE.name}')


if __name__ == '__main__':
    main()
