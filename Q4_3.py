# Name: Vishal Nayak
# ERP ID / Identifier: RU-25-11610
# Unit: 4
# Question Number: 4.3 - NumPy Numerical Weather/Sales Matrix Analyzer

import numpy as np
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
OUTPUT_FILE = BASE_DIR / 'numpy_analysis.txt'


def main():
    np.random.seed(42)  # Reproducible sample data for evaluation
    city_names = np.array(['Bhilai', 'Durg', 'Raipur', 'Bilaspur'])

    # 1D array of 120 daily values, reshaped as 30 days × 4 cities.
    values_1d = np.random.randint(100, 1000, size=120).astype(float)
    values = values_1d.reshape(30, 4)

    # Add a few invalid observations, then replace each using its column median.
    values[2, 1] = np.nan
    values[11, 2] = np.nan
    values[24, 0] = np.nan
    masked_values = np.ma.masked_invalid(values)
    column_medians = np.ma.median(masked_values, axis=0).filled(0)
    for column in range(values.shape[1]):
        missing_rows = np.isnan(values[:, column])
        values[missing_rows, column] = column_medians[column]

    weekly_view = values.reshape(3, 10, 4)

    row_sums = np.sum(values, axis=1)
    row_means = np.mean(values, axis=1)
    column_sums = np.sum(values, axis=0)
    column_means = np.mean(values, axis=0)
    column_stds = np.std(values, axis=0)
    highest_city_index = int(np.argmax(column_sums))

    second_week = weekly_view[1]  # Snapshot of generated data before replacement.
    raipur_first_week = weekly_view[0, :, 2]
    threshold = np.percentile(values, 90)
    outlier_values = values[values > threshold]  # Boolean indexing

    # Broadcasting: each day's city values are converted to percentage share.
    daily_totals = values.sum(axis=1, keepdims=True)
    percentage_share = np.divide(values, daily_totals, out=np.zeros_like(values), where=daily_totals != 0) * 100
    values_with_tax = values * 1.05  # 5% increase using scalar broadcasting

    lines = [
        'NUMPY WEATHER / SALES MATRIX ANALYSIS',
        '=' * 45,
        f'Original 1D array shape: {values_1d.shape}',
        f'30-day matrix shape: {values.shape}',
        f'Weekly view shape: {weekly_view.shape}',
        '',
        f'Row-wise sums (first 5 days): {np.round(row_sums[:5], 2)}',
        f'Row-wise means (first 5 days): {np.round(row_means[:5], 2)}',
        f'Column sums: {np.round(column_sums, 2)}',
        f'Column means: {np.round(column_means, 2)}',
        f'Column standard deviations: {np.round(column_stds, 2)}',
        f'City with highest total: {city_names[highest_city_index]}',
        '',
        f'Second week view shape: {second_week.shape}',
        f'Raipur values in first week: {np.round(raipur_first_week, 2)}',
        f'90th percentile threshold: {threshold:.2f}',
        f'Outlier values above 90th percentile: {np.round(outlier_values, 2)}',
        f'Column medians used for invalid values: {np.round(column_medians, 2)}',
        f'Percentage share for day 1: {np.round(percentage_share[0], 2)}',
        f'Values with 5% tax for day 1: {np.round(values_with_tax[0], 2)}',
    ]

    report = '\n'.join(lines)
    print(report)
    OUTPUT_FILE.write_text(report + '\n', encoding='utf-8')
    print(f'\nSaved analysis to {OUTPUT_FILE.name}')


if __name__ == '__main__':
    main()
