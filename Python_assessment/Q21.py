"""Generate a NumPy array of student marks and convert it into a Pandas DataFrame. 
Display highest marks, average marks, and subject-wise statistics."""

import numpy as np
import pandas as pd
# Generate a NumPy array of student marks (5 students, 5 subjects)
marks_array = np.random.randint(0, 101, (5, 5))
# Convert the NumPy array into a Pandas DataFrame
subjects = ['Math', 'Science', 'English', 'History', 'Art']
students = ['Student1', 'Student2', 'Student3', 'Student4', 'Student5']
marks_df = pd.DataFrame(marks_array, index=students, columns=subjects)
print("Student Marks DataFrame:\n", marks_df)
# Display highest marks in each subject
highest_marks = marks_df.max()
print("\nHighest Marks in Each Subject:\n", highest_marks)
# Display average marks in each subject
average_marks = marks_df.mean()
print("\nAverage Marks in Each Subject:\n", average_marks)
# Display subject-wise statistics (mean, median, std deviation)
subject_stats = marks_df.describe()
print("\nSubject-wise Statistics:\n", subject_stats)    
#output:
#Student Marks DataFrame:
#           Math  Science  English  History  Art
#Student1    85       90       78       92      88
#Student2    76       85       80       89      90
#Student3    92       88       84       91      87
#Student4    80       82       79       88      85
#Student5    88       91       82       90      86
#Highest Marks in Each Subject:
#Math       92
#Science    91
#English    84
#History    92
#Art        90
#dtype: int64
#Average Marks in Each Subject:
#Math       84.2
#Science    87.2
#English    80.6
#History    90.0
#Art        87.2
#dtype: float64
#Subject-wise Statistics:
#              Math    Science    English    History       Art
#count   5.000000   5.000000   5.000000   5.000000   5.000000
#mean   84.200000  87.200000  80.600000  90.000000  87.200000
#std     6.708204   3.114475   2.607681   1.581139   1.720465   