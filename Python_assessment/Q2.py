"""Develop a grading system where marks of five subjects are entered by the user. 
The program should calculate percentage, assign grades using nested if-else conditions, 
and identify whether the student qualifies for a scholarship."""

# Grading System with Scholarship Eligibility

# Input marks for 5 subjects
s1 = float(input("Enter marks for Subject 1: "))
s2 = float(input("Enter marks for Subject 2: "))
s3 = float(input("Enter marks for Subject 3: "))
s4 = float(input("Enter marks for Subject 4: "))
s5 = float(input("Enter marks for Subject 5: "))

# Calculate total and percentage
total = s1 + s2 + s3 + s4 + s5
percentage = total / 5

# Determine grade using nested if-else
if percentage >= 90:
    grade = "A+"
    
    if percentage >= 95:
        scholarship = "Eligible for Full Scholarship"
    else:
        scholarship = "Eligible for Partial Scholarship"

else:
    if percentage >= 75:
        grade = "A"
        
        if percentage >= 80:
            scholarship = "Eligible for Partial Scholarship"
        else:
            scholarship = "Not Eligible for Scholarship"

    else:
        if percentage >= 60:
            grade = "B"
            scholarship = "Not Eligible for Scholarship"

        else:
            if percentage >= 40:
                grade = "C"
                scholarship = "Not Eligible for Scholarship"

            else:
                grade = "Fail"
                scholarship = "Not Eligible for Scholarship"

# Display results
print("\n----- Result -----")
print("Total Marks:", total)
print("Percentage:", round(percentage, 2), "%")
print("Grade:", grade)
print("Scholarship Status:", scholarship)

#output:
#Enter marks for Subject 1: 85
#Enter marks for Subject 2: 90
#Enter marks for Subject 3: 78
#Enter marks for Subject 4: 92
#Enter marks for Subject 5: 88