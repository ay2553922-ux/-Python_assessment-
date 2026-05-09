"""Write a recursive function to calculate the sum of digits of a given number and compare it with iterative approach."""

# Recursive function to calculate sum of digits
def recursive_sum_of_digits(n):
    if n == 0:
        return 0
    else:
        return (n % 10) + recursive_sum_of_digits(n // 10)
# Iterative function to calculate sum of digits
def iterative_sum_of_digits(n):
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total
# Input from user
number = int(input("Enter a number: "))
# Calculate sum of digits using both approaches
recursive_sum = recursive_sum_of_digits(number)
iterative_sum = iterative_sum_of_digits(number)
# Display results
print("\nSum of digits (Recursive):", recursive_sum)
print("Sum of digits (Iterative):", iterative_sum)
# Compare results
if recursive_sum == iterative_sum:
    print("Both approaches yield the same result.")
else:
    print("Results differ between approaches.")
    
    #output:
    #Enter a number: 12345
    #Sum of digits (Recursive): 15
    #Sum of digits (Iterative): 15
    #Both approaches yield the same result. 