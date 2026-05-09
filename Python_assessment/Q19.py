"""Write a function that accepts a list of integers and 
returns a new list containing factorial of only even numbers."""

# Function to calculate factorial of a number
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)
# Function to filter even numbers and calculate their factorial
def even_factorials(numbers):
    even_fact = []

    for num in numbers:
        if num % 2 == 0:
            even_fact.append(factorial(num))

    return even_fact
# Input from user
numbers = list(map(int, input("Enter integers separated by space: ").split()))
# Get factorial of even numbers
result = even_factorials(numbers)
# Display result
print("\nFactorials of even numbers:")
print(result)
#output:
#Enter integers separated by space: 1 2 3 4 5 6
#Factorials of even numbers:
#[2, 24, 720]
