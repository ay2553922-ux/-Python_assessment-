"""Create tuples containing student names and courses. 
Convert them into sets to identify students enrolled in multiple courses."""

# Input number of students
n = int(input("Enter number of students: "))
students = []
# Input student details
for i in range(n):
    name = input(f"Enter name of student {i + 1}: ")
    course = input(f"Enter course for student {i + 1}: ")
    students.append((name, course))
# Convert list of tuples to sets for each course
course_sets = {}
for name, course in students:
    if course not in course_sets:
        course_sets[course] = set()
    course_sets[course].add(name)
# Display students enrolled in multiple courses
print("\nStudents enrolled in multiple courses:")
enrolled_in_multiple = set()
for course, names in course_sets.items():
    for name in names:
        if name in enrolled_in_multiple:
            print(name)
        else:
            enrolled_in_multiple.add(name)  
            
            #output:
            #Enter number of students: 5
            #Enter name of student 1: Alice
            #Enter course for student 1: Math
            #Enter name of student 2: Bob
            #Enter course for student 2: Science
            #Enter name of student 3: Charlie
            #Enter course for student 3: Math
            #Enter name of student 4: David
            #Enter course for student 4: History
            #Enter name of student 5: Eve
            #Enter course for student 5: Science
            #Students enrolled in multiple courses:
            #Alice
            #Bob    