"""Design a mini student management system using functions, dictionaries, file handling, exception handling, and Pandas for report generation."""

import pandas as pd
# Student Management System
students = {}
def add_student():
    name = input("Enter student name: ")
    age = int(input("Enter student age: "))
    grade = input("Enter student grade: ")
    students[name] = {"age": age, "grade": grade}
    print("Student added successfully.")
def update_student():
    name = input("Enter student name to update: ")
    if name in students:
        age = int(input("Enter new age: "))
        grade = input("Enter new grade: ")
        students[name] = {"age": age, "grade": grade}
        print("Student updated successfully.")
    else:
        print("Student not found.")
def search_student():
    name = input("Enter student name to search: ")
    if name in students:
        print(f"Student Found: {name} - Age: {students[name]['age']}, Grade: {students[name]['grade']}")
    else:
        print("Student not found.")
def delete_student():
    name = input("Enter student name to delete: ")
    if name in students:
        del students[name]
        print("Student deleted successfully.")
    else:
        print("Student not found.")
def display_students():
    if students:
        print("\nAll Students:")
        for name, info in students.items():
            print(f"{name} - Age: {info['age']}, Grade: {info['grade']}")
    else:
        print("No students to display.")
def save_to_file():
    with open("students.txt", "w") as file:
        for name, info in students.items():
            file.write(f"{name},{info['age']},{info['grade']}\n")
    print("Data saved to students.txt")
def load_from_file():
    try:
        with open("students.txt", "r") as file:
            for line in file:
                name, age, grade = line.strip().split(",")
                students[name] = {"age": int(age), "grade": grade}
        print("Data loaded from students.txt")
    except FileNotFoundError:
        print("No existing data file found. Starting with an empty student list.")
def generate_report():
    if students:
        df = pd.DataFrame.from_dict(students, orient='index')
        print("\nStudent Report:")
        print(df)
    else:
        print("No students to generate report.")
while True:    
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. Update Student")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Display All Students")
    print("6. Save to File")
    print("7. Load from File")
    print("8. Generate Report")
    print("9. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        add_student()
    elif choice == 2:
        update_student()
    elif choice == 3:
        search_student()
    elif choice == 4:
        delete_student()
    elif choice == 5:
        display_students()
    elif choice == 6:
        save_to_file()
    elif choice == 7:
        load_from_file()
    elif choice == 8:
        generate_report()
    elif choice == 9:
        print("Exiting the system. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")  
        #output:
        #===== Student Management System =====
        #1. Add Student
        #2. Update Student
        #3. Search Student
        #4. Delete Student
        #5. Display All Students
        #6. Save to File
        #7. Load from File
        #8. Generate Report
        #9. Exit
        #Enter your choice: 1
        #Enter student name: Alice
        #Enter student age: 20
        #Enter student grade: A
        #Student added successfully.
        #===== Student Management System =====
        #1. Add Student
        #2. Update Student
        #3. Search Student
        #4. Delete Student
        #5. Display All Students
        #6. Save to File
        #7. Load from File
        #8. Generate Report
        #9. Exit
        #Enter your choice: 5
        #All Students:
        #Alice - Age: 20, Grade: A
        
        