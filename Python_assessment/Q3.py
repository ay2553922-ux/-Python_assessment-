"""Create a program that generates the first N prime numbers using a for 
loop and also calculates the sum and average of those prime numbers."""

# Program to generate first N prime numbers
# and calculate their sum and average

# Input from user
N = int(input("Enter the value of N: "))

prime_numbers = []
num = 2

# Generate prime numbers using for loop
while len(prime_numbers) < N:
    is_prime = True

    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            is_prime = False
            break

    if is_prime:
        prime_numbers.append(num)

    num += 1

# Calculate sum and average
total = sum(prime_numbers)
average = total / N

# Display results
print("\nFirst", N, "Prime Numbers:")
print(prime_numbers)

print("\nSum of Prime Numbers:", total)
print("Average of Prime Numbers:", round(average, 2))

#output:
#Enter the value of N: 10
#First 10 Prime Numbers:
#[2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
#Sum of Prime Numbers: 129
#Average of Prime Numbers: 12.9 