"""Create a program that stores employee records in tuples. Each 
tuple should contain employee ID, name, and salary. Display employees 
whose salary is above the average salary."""

# Program to store employee records in tuples
# and display employees with salary above average

# Input number of employees
n = int(input("Enter number of employees: "))

employees = []

# Input employee details
for i in range(n):
    print(f"\nEnter details for Employee {i + 1}")
    
    emp_id = int(input("Employee ID: "))
    name = input("Employee Name: ")
    salary = float(input("Employee Salary: "))

    # Store record as tuple
    employee = (emp_id, name, salary)
    employees.append(employee)

# Calculate average salary
total_salary = 0

for emp in employees:
    total_salary += emp[2]

average_salary = total_salary / n

# Display average salary
print("\nAverage Salary:", round(average_salary, 2))

# Display employees with salary above average
print("\nEmployees with Salary Above Average:")

found = False

for emp in employees:
    if emp[2] > average_salary:
        print("ID:", emp[0], "| Name:", emp[1], "| Salary:", emp[2])
        found = True

if not found:
    print("No employee has salary above average.")
    
    #output:
    #Enter number of employees: 3
    #Enter details for Employee 1
    #Employee ID: 101
    #Employee Name: Alice
    #Employee Salary: 50000
    #Enter details for Employee 2
    #Employee ID: 102
    #Employee Name: Bob
    #Employee Salary: 60000
    #Enter details for Employee 3
    #Employee ID: 103
    #Employee Name: Charlie
    #Employee Salary: 55000
    #Average Salary: 55000.0
    #Employees with Salary Above Average:
    #ID: 102 | Name: Bob | Salary: 60000.0  