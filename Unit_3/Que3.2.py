# Unit: 3
# Question: 3.2 - University Employee & Payroll System

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(self.emp_id, self.name, self.department,
              "Monthly salary:", self.calculate_salary())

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
        self.attendance_factor = attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor

employees = []

while True:
    print("\n1.Full-time  2.Part-time  3.Intern  4.Payroll report  5.Exit")
    try:
        choice = int(input("Enter choice: "))
        if choice == 5:
            break
        if choice == 4:
            total = 0
            print("\n===== MONTHLY PAYROLL =====")
            for emp in employees:
                emp.display_info()
                total += emp.calculate_salary()
            print("Total expenditure:", total)
            continue

        emp_id = input("Employee ID: ")
        name = input("Name: ")
        department = input("Department: ")

        if choice == 1:
            salary = float(input("Base salary: "))
            hra = float(input("HRA: "))
            da = float(input("DA: "))
            bonus = float(input("Bonus: "))
            employees.append(FullTimeEmployee(emp_id, name, department, salary, hra, da, bonus))
        elif choice == 2:
            rate = float(input("Hourly rate: "))
            hours = float(input("Hours worked: "))
            employees.append(PartTimeEmployee(emp_id, name, department, rate, hours))
        elif choice == 3:
            stipend = float(input("Fixed stipend: "))
            attendance = float(input("Attendance factor (0 to 1): "))
            employees.append(Intern(emp_id, name, department, stipend, attendance))
        else:
            print("Invalid choice.")
    except ValueError:
        print("Please enter valid numeric values.")