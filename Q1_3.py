# Name: Vishal Nayak
# ERP ID / Identifier: RU-25-11610
# Unit: 1
# Question Number: 1.3 - Immutable Student Gradebook Analytics


def get_grade(percentage):
    if percentage >= 90:
        return 'A'
    if percentage >= 75:
        return 'B'
    if percentage >= 60:
        return 'C'
    if percentage >= 40:
        return 'D'
    return 'F'


def main():
    print('=== IMMUTABLE STUDENT GRADEBOOK ANALYTICS ===')
    try:
        count = int(input('Enter number of students: '))
        if count <= 0:
            raise ValueError('Number of students must be positive.')
    except ValueError as error:
        print('Invalid input:', error)
        return

    students = []
    subject_totals = [0.0, 0.0, 0.0, 0.0]
    subject_names = ['Python', 'Mathematics', 'Computer Science', 'Communication']

    for index in range(count):
        print(f'\nStudent {index + 1}')
        roll_no = input('Roll number: ').strip()
        name = input('Name: ').strip()
        marks = []
        for subject in subject_names:
            while True:
                try:
                    mark = float(input(f'{subject} marks (0-100): '))
                    if not 0 <= mark <= 100:
                        print('Marks must be between 0 and 100.')
                        continue
                    marks.append(mark)
                    break
                except ValueError:
                    print('Please enter a valid number.')
        # A tuple of tuples keeps the stored student records immutable.
        student_record = (roll_no, name, tuple(marks))
        students.append(student_record)
        for subject_index, mark in enumerate(marks):
            subject_totals[subject_index] += mark

    student_results = []
    print('\n--- Student Result Report ---')
    for roll_no, name, marks in students:  # Tuple unpacking
        total = sum(marks)
        percentage = total / len(marks)
        grade = get_grade(percentage)
        student_results.append((name, percentage, grade, total))
        print(f'{roll_no:<12} {name:<20} Total: {total:6.1f}/400  '
              f'Percentage: {percentage:6.2f}%  Grade: {grade}')

    topper = max(student_results, key=lambda item: item[1])
    lowest = min(student_results, key=lambda item: item[1])
    averages = [total / count for total in subject_totals]
    passed_all = sum(all(mark >= 40 for mark in marks) for _, _, marks in students)
    ranked_names = tuple(item[0] for item in sorted(student_results, key=lambda item: item[1], reverse=True))

    print('\n--- Class Analytics ---')
    print(f'Topper: {topper[0]} ({topper[1]:.2f}%)')
    print(f'Lowest scorer: {lowest[0]} ({lowest[1]:.2f}%)')
    print('Subject-wise averages:')
    for subject, average in zip(subject_names, averages):
        print(f'  {subject}: {average:.2f}')
    print(f'Students passing all subjects: {passed_all}/{count}')
    print('Ranked tuple of student names:', ranked_names)
    print('\nOriginal nested tuple:', tuple(students))


if __name__ == '__main__':
    main()
