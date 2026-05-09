"""Create a text file containing student marks. Read the file and display 
the topper, average marks, and students scoring below average."""

# Create and write student data to a file
file = open("students.txt", "w")

n = int(input("Enter number of students: "))

for i in range(n):
    name = input("Enter student name: ")
    marks = int(input("Enter marks: "))
    file.write(name + " " + str(marks) + "\n")

file.close()

# Read file and process data
file = open("students.txt", "r")

students = []
total_marks = 0

for line in file:
    name, marks = line.split()
    marks = int(marks)
    students.append((name, marks))
    total_marks += marks

file.close()

# Calculate average
average = total_marks / len(students)

# Find topper
topper = students[0]

for student in students:
    if student[1] > topper[1]:
        topper = student

# Display results
print("\n----- Results -----")
print("Topper:", topper[0], "with", topper[1], "marks")
print("Average Marks:", round(average, 2))

# Students below average
print("\nStudents scoring below average:")

found = False

for student in students:
    if student[1] < average:
        print(student[0], "-", student[1])
        found = True

if not found:
    print("No student below average.")
    
    #output:
    #Enter number of students: 3
    #Enter student name: Alice
    #Enter marks: 85
    #Enter student name: Bob
    #Enter marks: 78
    #Enter student name: Charlie
    #Enter marks: 92
    #----- Results -----
    #Topper: Charlie with 92 marks
    #Average Marks: 85.0
    #Students scoring below average:
    #Bob - 78