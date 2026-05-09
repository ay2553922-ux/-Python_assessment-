"""Design a Python function that accepts a list of integers and returns the 
second largest and second smallest element without using built-in sorting functions."""

# Function to find second largest and second smallest elements

def find_second_largest_smallest(numbers):
    
    # Remove duplicates manually
    unique_numbers = []
    
    for num in numbers:
        if num not in unique_numbers:
            unique_numbers.append(num)

    # Check if there are at least 2 unique elements
    if len(unique_numbers) < 2:
        return "List must contain at least two unique elements."

    # Initialize variables
    smallest = second_smallest = float('inf')
    largest = second_largest = float('-inf')

    # Find largest, second largest, smallest, second smallest
    for num in unique_numbers:

        # Smallest and second smallest
        if num < smallest:
            second_smallest = smallest
            smallest = num
        elif num < second_smallest:
            second_smallest = num

        # Largest and second largest
        if num > largest:
            second_largest = largest
            largest = num
        elif num > second_largest:
            second_largest = num

    return second_smallest, second_largest


# Input from user
numbers = list(map(int, input("Enter integers separated by space: ").split()))

# Function call
result = find_second_largest_smallest(numbers)

# Display result
if isinstance(result, tuple):
    print("Second Smallest Element:", result[0])
    print("Second Largest Element:", result[1])
else:
    print(result)
    
    #output:
    #Enter integers separated by space: 5 3 8 1 4
    #Second Smallest Element: 3
    #Second Largest Element: 5
