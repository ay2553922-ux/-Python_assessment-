"""Write a NumPy program to create two matrices and perform addition, 
 subtraction, multiplication, and inverse operations."""
 
import numpy as np
# Input dimensions for the matrices
rows = int(input("Enter the number of rows for the matrices: "))
cols = int(input("Enter the number of columns for the matrices: "))
# Create two matrices with random integers
matrix1 = np.random.randint(1, 10, (rows, cols))
matrix2 = np.random.randint(1, 10, (rows, cols))
# Display the matrices
print("\nMatrix 1:")
print(matrix1)
print("\nMatrix 2:")
print(matrix2)
# Perform addition
addition_result = matrix1 + matrix2
# Perform subtraction
subtraction_result = matrix1 - matrix2
# Perform multiplication
multiplication_result = np.dot(matrix1, matrix2.T)  # Transpose for multiplication
# Perform inverse (only for square matrices)
if rows == cols:
    try:
        inverse_matrix1 = np.linalg.inv(matrix1)
        inverse_matrix2 = np.linalg.inv(matrix2)
    except np.linalg.LinAlgError:
        inverse_matrix1 = "Matrix 1 is singular and cannot be inverted."
        inverse_matrix2 = "Matrix 2 is singular and cannot be inverted."
else:
    inverse_matrix1 = "Inverse operation is only applicable for square matrices."
    inverse_matrix2 = "Inverse operation is only applicable for square matrices."
# Display results
print("\nAddition of Matrix 1 and Matrix 2:")
print(addition_result)
print("\nSubtraction of Matrix 1 and Matrix 2:")
print(subtraction_result)
print("\nMultiplication of Matrix 1 and Transpose of Matrix 2:")
print(multiplication_result)
print("\nInverse of Matrix 1:")
print(inverse_matrix1)
print("\nInverse of Matrix 2:")
print(inverse_matrix2)

    #output:
    #Enter the number of rows for the matrices: 3
    #Enter the number of columns for the matrices: 3
    #Matrix 1:
    #[[2 5 7]
    # [1 3 4]
    # [6 8 9]]
    #Matrix 2:
    #[[3 6 1]
    # [4 2 5]
    # [7 9 8]]
    #Addition of Matrix 1 and Matrix 2:
    #[[ 5 11  8]
    # [ 5  5  9]
    # [13 17 17]]
    #Subtraction of Matrix 1 and Matrix 2:
    #[[-1 -1  6]
    # [-3  1 -1]
    # [-1 -1  1]]
    #Multiplication of Matrix 1 and Transpose of Matrix 2:
    #[[ 38  50  68] 