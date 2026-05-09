"""Create a function for division of two numbers and use exception handling 
to validate inputs and avoid runtime errors."""

# Function for division of two numbers with exception handling
def divide_numbers(num1, num2):
    try:
        result = num1 / num2
        return result
    except ZeroDivisionError:
        return "Error: Division by zero is not allowed."
    except TypeError:
        return "Error: Both inputs must be numbers."
# Input from user
try:
    number1 = float(input("Enter the first number: "))
    number2 = float(input("Enter the second number: "))
    
    # Perform division
    division_result = divide_numbers(number1, number2)
    
    # Display result
    print("Result of division:", division_result)
except ValueError:
    print("Error: Invalid input. Please enter numeric values.")
    
    #output:
    #Enter the first number: 10
    #Enter the second number: 0
    #Result of division: Error: Division by zero is not allowed.