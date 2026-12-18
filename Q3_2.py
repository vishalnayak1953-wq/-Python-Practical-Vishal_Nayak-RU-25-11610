# Name: Vishal Nayak
# ERP ID / Identifier: RU-25-11610
# Unit: 3
# Question Number: 3.2 - University Employee & Payroll System


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f'{self.emp_id:<7} {self.name:<18} {self.department:<15}'


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend = stipend
        self.attendance_factor = max(0, min(attendance_factor, 1))

    def calculate_salary(self):
        return self.stipend * self.attendance_factor


def main():
    # Mixed subclass objects are stored together and processed polymorphically.
    employees = [
        FullTimeEmployee('E101', 'Aarav Sharma', 'IT', 40000, 8000, 5000, 3000),
        FullTimeEmployee('E102', 'Meera Verma', 'Accounts', 35000, 7000, 4500, 2500),
        PartTimeEmployee('E103', 'Kabir Singh', 'Library', 350, 60),
        PartTimeEmployee('E104', 'Anaya Das', 'Lab', 300, 45),
        Intern('I201', 'Riya Patel', 'IT', 12000, 0.95),
        Intern('I202', 'Arjun Rao', 'Research', 10000, 0.80),
    ]

    print('UNIVERSITY MONTHLY PAYROLL REPORT')
    print('-' * 78)
    print(f"{'ID':<7} {'Name':<18} {'Department':<15} {'Monthly Salary':>16}  {'Type'}")
    print('-' * 78)
    total_expenditure = 0.0
    for employee in employees:
        salary = employee.calculate_salary()  # Method selected by actual object type
        total_expenditure += salary
        employee_type = type(employee).__name__
        print(f'{employee.display_info()} ₹{salary:>13,.2f}  {employee_type}')
    print('-' * 78)
    print(f'Total monthly expenditure: ₹{total_expenditure:,.2f}')
    print('Number of employees:', len(employees))


if __name__ == '__main__':
    main()
