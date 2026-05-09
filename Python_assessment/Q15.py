"""Write a Pandas program to read employee data from a CSV file and 
display department-wise average salary and highest salary employee."""

# Pandas program to read employee data and display department-wise average salary
# and highest salary employee from a CSV file
import pandas as pd
# Read employee data from CSV file
file_path = "employee_data.csv"  # Ensure this file exists with appropriate data
try:
    df = pd.read_csv(file_path)
except FileNotFoundError:
    print(f"Error: The file '{file_path}' was not found.")
    exit()  
except pd.errors.EmptyDataError:
    print(f"Error: The file '{file_path}' is empty.")
    exit()
except pd.errors.ParserError:
    print(f"Error: The file '{file_path}' is not in a valid CSV format.")
    exit()
# Check if required columns exist
required_columns = {'EmployeeID', 'Name', 'Department', 'Salary'}
if not required_columns.issubset(df.columns):
    print(f"Error: The file must contain the following columns: {required_columns}")
    exit()
# Group by department and calculate average salary
dept_avg_salary = df.groupby('Department')['Salary'].mean()
print("Department-wise Average Salary:")
print(dept_avg_salary)
# Find the highest salary employee in each department
highest_salary_employees = df.loc[df.groupby('Department')['Salary'].idxmax()]
print("\nHighest Salary Employee in Each Department:")
for index, row in highest_salary_employees.iterrows():
    print(f"Department: {row['Department']} | Employee: {row['Name']} | Salary: {row['Salary']}")   
#output:
#Department-wise Average Salary:
#Department
#HR          55000.0
#IT          75000.0
#Sales       60000.0
#Name: Salary, dtype: float64
#Highest Salary Employee in Each Department:
#Department: HR | Employee: Alice | Salary: 55000
#Department: IT | Employee: Bob | Salary: 75000
#Department: Sales | Employee: Charlie | Salary: 60000  