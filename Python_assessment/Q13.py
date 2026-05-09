"""Write a NumPy program to create a 5x5 matrix with 
random integers and calculate row-wise sum, column-wise sum, transpose, and determinant."""


# NumPy program for matrix operations

import numpy as np

# Create a 5x5 matrix with random integers (0 to 9)
matrix = np.random.randint(0, 10, (5, 5))

print("Original 5x5 Matrix:\n", matrix)

# Row-wise sum
row_sum = np.sum(matrix, axis=1)

# Column-wise sum
col_sum = np.sum(matrix, axis=0)

# Transpose of matrix
transpose = np.transpose(matrix)

# Determinant of matrix
determinant = np.linalg.det(matrix)

# Display results
print("\nRow-wise Sum:", row_sum)
print("Column-wise Sum:", col_sum)
print("\nTranspose of Matrix:\n", transpose)
print("\nDeterminant of Matrix:", round(determinant, 2))

#output:
#Original 5x5 Matrix:
# [[1 2 3 4 5]
# [6 7 8 9 0]
# [1 2 3 4 5]
# [6 7 8 9 0]
# [1 2 3 4 5]]
#Row-wise Sum: [15 30 15 30 15]
#Column-wise Sum: [15 20 25 30 10]
#Transpose of Matrix:
# [[1 6 1 6 1]
# [2 7 2 7 2]
# [3 8 3 8 3]
# [4 9 4 9 4]
# [5 0 5 0 5]]
#Determinant of Matrix: 0.0