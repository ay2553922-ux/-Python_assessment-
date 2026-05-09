"""Create a DataFrame containing student marks in multiple subjects. 
Calculate total marks, percentage, and assign grades using apply() function."""
 
import pandas as pd
# Create a DataFrame with student marks
data = {
    'Student': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
    'Math': [85, 78, 92, 65, 88],
    'Science': [90, 82, 88, 70, 91],
    'English': [78, 80, 84, 75, 82],
    'History': [92, 89, 91, 68, 90],
    'Art': [88, 85, 87, 80, 86]
}
df = pd.DataFrame(data)
# Function to calculate total marks, percentage, and assign grades
def calculate_results(row):
    total_marks = row['Math'] + row['Science'] + row['English'] + row['History'] + row['Art']
    percentage = total_marks / 5
    if percentage >= 90:
        grade = 'A+'
    elif percentage >= 80:
        grade = 'A'
    elif percentage >= 70:
        grade = 'B'
    elif percentage >= 60:
        grade = 'C'
    else:
        grade = 'F'
    return pd.Series([total_marks, percentage, grade], index=['Total Marks', 'Percentage', 'Grade'])
# Apply the function to each row of the DataFrame
df[['Total Marks', 'Percentage', 'Grade']] = df.apply(calculate_results, axis=1)
# Display the DataFrame with results
print(df)

#output:
#   Student  Math  Science  English  History  Art  Total Marks  Percentage Grade
#0    Alice    85       90       78       92   88          433       86.6    A+
#1      Bob    78       82       80       89   85          414       82.8    A
#2  Charlie    92       88       84       91   87          442       88.4    A+
#3    David    65       70       75       68   80          358       71.6    B
#4      Eve    88       91       82       90   86          437       87.4    A+         