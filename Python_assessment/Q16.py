"""Write a Python program using functions and loops to generate 
Fibonacci numbers up to N and store only even Fibonacci numbers in a list."""

# Function to generate Fibonacci numbers up to N
def generate_fibonacci(n):
    fib_sequence = []
    a, b = 0, 1

    while a <= n:
        fib_sequence.append(a)
        a, b = b, a + b

    return fib_sequence
# Function to filter even Fibonacci numbers
def filter_even_fibonacci(fib_sequence):
    even_fib = []

    for num in fib_sequence:
        if num % 2 == 0:
            even_fib.append(num)

    return even_fib
# Input from user
N = int(input("Enter the value of N: "))
# Generate Fibonacci numbers
fibonacci_numbers = generate_fibonacci(N)
# Filter even Fibonacci numbers
even_fibonacci_numbers = filter_even_fibonacci(fibonacci_numbers)
# Display results
print("\nFibonacci numbers up to", N, ":")
print(fibonacci_numbers)
print("\nEven Fibonacci numbers up to", N, ":")
print(even_fibonacci_numbers)
#output:
#Enter the value of N: 30
#Fibonacci numbers up to 30 :
#[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
#Even Fibonacci numbers up to 30 :
#[0, 2, 8, 34]
