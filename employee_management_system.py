# Employee Management System
# Allows managing employee records, updating salaries and IDs, 
# and saving data to a CSV file

import csv

class Employee:
    def __init__(self, fname, lname, empid, title, salary):
        self.fname = fname
        self.lname = lname
        self.empid = empid
        self.title = title
        self.salary = salary
        self.salary_increases = 0  # Tracks number of salary increases

    def increase_salary(self, percent):
        if percent > 0:
            self.salary += self.salary * percent
            self.salary_increases += 1
        else:
            print("Increase must be greater than 0")

    def get_salary_increases(self):
        return self.salary_increases

def read_employees(file_name):
    employee_list = []
    with open(file_name, 'r') as f:
        reader = csv.reader(f)
        for row in reader:
            employee_list.append(row)
    return employee_list

def write_employees(employee_list, file_name):
    with open(file_name, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerows(employee_list)

def update_salary(employee_list):
    empid = input("Enter Employee ID: ")
    found = False
    for i in range(len(employee_list)):
        if employee_list[i][0] == empid:
            new_salary = int(input("Enter new salary: "))
            employee_list[i][4] = str(new_salary)
            print(f"Salary for Employee ID {empid} updated.")
            found = True
            break
    if not found:
        print("Employee not found.")
    write_employees(employee_list, 'employees.csv')

def update_id(employee_list):
    empid = input("Enter current Employee ID: ")
    found = False
    for i in range(len(employee_list)):
        if employee_list[i][0] == empid:
            new_id = input("Enter new ID: ")
            employee_list[i][0] = new_id
            print(f"Employee ID updated from {empid} to {new_id}.")
            found = True
            break
    if not found:
        print("Employee not found.")
    write_employees(employee_list, 'employees.csv')

# Main program
employees = read_employees('employees.csv')
while True:
    print("\nMenu: 1=Update Salary, 2=Update ID, 3=Exit")
    choice = input("Enter choice: ")
    if choice == '1':
        update_salary(employees)
    elif choice == '2':
        update_id(employees)
    elif choice == '3':
        break
    else:
        print("Invalid choice")