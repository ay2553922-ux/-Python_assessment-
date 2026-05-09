"""Develop a menu-driven mathematical utility program using functions for factorial, 
prime checking, and Armstrong number checking."""

# Function to calculate factorial
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)
# Function to check if a number is prime
def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True
# Function to check if a number is an Armstrong number
def is_armstrong(num):
    order = len(str(num))
    sum_of_digits = sum(int(digit) ** order for digit in str(num))
    return num == sum_of_digits
# Menu-driven program
while True:
    print("\nMathematical Utility Program")
    print("1. Calculate Factorial")
    print("2. Check Prime Number")
    print("3. Check Armstrong Number")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == '1':
        number = int(input("Enter a number to calculate its factorial: "))
        print(f"Factorial of {number} is {factorial(number)}")

    elif choice == '2':
        number = int(input("Enter a number to check if it's prime: "))
        if is_prime(number):
            print(f"{number} is a prime number.")
        else:
            print(f"{number} is not a prime number.")

    elif choice == '3':
        number = int(input("Enter a number to check if it's an Armstrong number: "))
        if is_armstrong(number):
            print(f"{number} is an Armstrong number.")
        else:
            print(f"{number} is not an Armstrong number.")

    elif choice == '4':
        print("Exiting the program. Goodbye!")
        break

    else:
        print("Invalid choice. Please enter a number between 1 and 4.")
        
        #output:
        #Mathematical Utility Program
        #1. Calculate Factorial
        #2. Check Prime Number
        #3. Check Armstrong Number
        #4. Exit
        #Enter your choice (1-4): 1
        #Enter a number to calculate its factorial: 5
        #Factorial of 5 is 120  