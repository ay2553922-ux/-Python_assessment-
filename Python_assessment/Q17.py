"""Create a program that checks whether numbers entered by the 
user are Armstrong numbers using loops and conditional statements."""

# Function to check if a number is an Armstrong number
def is_armstrong(num):
    # Convert number to string to iterate through digits
    str_num = str(num)
    num_digits = len(str_num)
    
    # Calculate the sum of the digits raised to the power of the number of digits
    armstrong_sum = sum(int(digit) ** num_digits for digit in str_num)
    
    # Check if the calculated sum is equal to the original number
    return armstrong_sum == num
# Input from user
number = int(input("Enter a number: "))
# Check if the number is an Armstrong number
if is_armstrong(number):
    print(f"{number} is an Armstrong number.")
else:
    print(f"{number} is NOT an Armstrong number.")
    
    #output:
    #Enter a number: 153
    #153 is an Armstrong number.    