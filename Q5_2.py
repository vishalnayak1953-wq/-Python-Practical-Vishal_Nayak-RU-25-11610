# Name: Vishal Nayak
# ERP ID / Identifier: RU-25-11610
# Unit: 5
# Question Number: 5.2 - Multi-Chart Student Performance Report

from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Allows chart generation in environments without a display.
import matplotlib.pyplot as plt


BASE_DIR = Path(__file__).resolve().parent
RESULTS_FILE = BASE_DIR / 'student_results.csv'


def grade_for_percentage(value):
    if value >= 90:
        return 'A'
    if value >= 80:
        return 'B'
    if value >= 70:
        return 'C'
    if value >= 60:
        return 'D'
    return 'F'


def main():
    # Twenty-five sample students and marks in five subjects.
    data = {
        'Student': [f'Student_{i:02d}' for i in range(1, 26)],
        'Python': [88, 76, 92, 65, 81, 73, 95, 58, 84, 79, 90, 68, 74, 87, 62, 96, 83, 71, 89, 55, 77, 85, 93, 66, 80],
        'Mathematics': [82, 69, 94, 72, 78, 81, 91, 60, 86, 75, 88, 64, 79, 90, 67, 97, 80, 73, 85, 57, 76, 89, 92, 70, 83],
        'Statistics': [85, 72, 90, 68, 80, 77, 93, 61, 82, 74, 91, 66, 78, 88, 63, 95, 84, 70, 87, 59, 75, 86, 94, 65, 81],
        'Computer_Science': [91, 78, 96, 70, 85, 80, 98, 62, 88, 82, 93, 69, 81, 92, 66, 99, 86, 74, 90, 58, 79, 87, 95, 68, 84],
        'Communication': [86, 74, 89, 75, 83, 79, 92, 67, 85, 80, 87, 72, 82, 91, 70, 94, 88, 76, 90, 64, 81, 84, 96, 73, 85],
    }
    df = pd.DataFrame(data)
    subjects = ['Python', 'Mathematics', 'Statistics', 'Computer_Science', 'Communication']
    df['Total'] = df[subjects].sum(axis=1)
    df['Percentage'] = df['Total'] / len(subjects)
    df['Grade'] = df['Percentage'].apply(grade_for_percentage)
    df.to_csv(RESULTS_FILE, index=False)

    subject_averages = df[subjects].mean()
    grade_counts = df['Grade'].value_counts().reindex(['A', 'B', 'C', 'D', 'F'], fill_value=0)

    # (a) Bar chart: subject averages with value labels.
    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.bar(subject_averages.index, subject_averages.values, label='Average marks')
    ax.set_title('Average Marks by Subject')
    ax.set_xlabel('Subject')
    ax.set_ylabel('Average Marks')
    ax.set_ylim(0, 110)
    ax.grid(axis='y', linestyle='--', alpha=0.5)
    ax.legend()
    ax.tick_params(axis='x', rotation=15)
    for bar, value in zip(bars, subject_averages.values):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1,
                f'{value:.1f}', ha='center', va='bottom')
    fig.tight_layout()
    fig.savefig(BASE_DIR / 'subject_average.png', dpi=300)
    plt.close(fig)

    # (b) Pie chart: grade distribution with the largest slice exploded.
    largest_index = int(grade_counts.to_numpy().argmax())
    explode = [0.10 if index == largest_index else 0 for index in range(len(grade_counts))]
    fig, ax = plt.subplots(figsize=(8, 7))
    nonzero = grade_counts[grade_counts > 0]
    nonzero_explode = [explode[list(grade_counts.index).index(grade)] for grade in nonzero.index]
    ax.pie(nonzero.values, labels=nonzero.index, autopct='%1.1f%%',
           startangle=90, explode=nonzero_explode, shadow=False)
    ax.set_title('Student Grade Distribution')
    ax.legend(nonzero.index, title='Grade', loc='best')
    fig.tight_layout()
    fig.savefig(BASE_DIR / 'grade_distribution.png', dpi=300)
    plt.close(fig)

    # (c) Histogram: overall student percentages.
    fig, ax = plt.subplots(figsize=(9, 6))
    ax.hist(df['Percentage'], bins=8, edgecolor='black', label='Students')
    ax.set_title('Distribution of Overall Percentages')
    ax.set_xlabel('Overall Percentage')
    ax.set_ylabel('Number of Students')
    ax.grid(axis='y', linestyle='--', alpha=0.5)
    ax.legend()
    fig.tight_layout()
    fig.savefig(BASE_DIR / 'percentage_histogram.png', dpi=300)
    plt.close(fig)

    print('SUBJECT AVERAGES')
    print(subject_averages.round(2).to_string())
    print('\nGRADE DISTRIBUTION')
    print(grade_counts.to_string())
    print('\nStudent results saved to:', RESULTS_FILE.name)
    print('Charts saved: subject_average.png, grade_distribution.png, percentage_histogram.png')


if __name__ == '__main__':
    main()
