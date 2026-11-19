# Israel Colman
# 11/18/2026

class employee:

    company = 'DataPulse'

    def __init__(self, name, department, salary):
        self.name = name
        self.department = department
        self.salary = salary

    def display_info(self):
        print(f'Employee Company: {employee.company}')
        print(f'Employee Name: {self.name}')
        print(f'Employee Department: {self.department}')
        print(f'Employee Salary: {self.salary}')

    def annual_bonus(self):
        bonus = self.salary * 0.10
        print(f'Employee Bonus: {bonus}')


name1 = input('Enter Employee Name: ')
department1 = input('Enter Department: ')
salary1 = float(input('Enter Salary: '))

name2 = input('Enter Employee Name: ')
department2 = input('Enter Department: ')
salary2 = float(input('Enter Salary: '))

employee1 = employee(name1, department1, salary1)
employee2 = employee(name2, department2, salary2) 

employee1.display_info()
employee1.annual_bonus()

employee2.display_info()
employee2.annual_bonus()