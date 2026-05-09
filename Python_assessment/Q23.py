"""Write a program to print a pyramid pattern of numbers and 
calculate the sum of all numbers printed in the pattern."""

# Function to print pyramid pattern and calculate sum
def pyramid_pattern(n):
    total_sum = 0

    for i in range(1, n + 1):
        # Print spaces for pyramid shape
        print(' ' * (n - i), end='')

        # Print numbers in the current row
        for j in range(1, i + 1):
            print(j, end=' ')
            total_sum += j

        print()  # Move to the next line

    return total_sum
# Input from user
N = int(input("Enter the number of rows for the pyramid: "))
# Print pyramid pattern and calculate sum
result_sum = pyramid_pattern(N)
# Display the sum of all numbers printed in the pattern
print("\nSum of all numbers in the pyramid pattern:", result_sum)
#output:
#Enter the number of rows for the pyramid: 5
#    1
#   1 2
#  1 2 3
# 1 2 3 4
#1 2 3 4 5
#Sum of all numbers in the pyramid pattern: 35  