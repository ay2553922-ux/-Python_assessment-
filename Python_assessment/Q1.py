"""Write a Python program that accepts a paragraph from 
the user and calculates the number of uppercase letters, 
lowercase letters, digits, spaces, and special characters. 
Display the result in descending order based on frequency."""

# Program to count uppercase, lowercase, digits, spaces, and special characters

# Input paragraph from user
text = input("Enter a paragraph:\n")

# Initialize counters
uppercase = 0
lowercase = 0
digits = 0
spaces = 0
special = 0

# Count characters
for ch in text:
    if ch.isupper():
        uppercase += 1
    elif ch.islower():
        lowercase += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

# Store results in a dictionary
result = {
    "Uppercase Letters": uppercase,
    "Lowercase Letters": lowercase,
    "Digits": digits,
    "Spaces": spaces,
    "Special Characters": special
}

# Sort results in descending order of frequency
sorted_result = sorted(result.items(), key=lambda x: x[1], reverse=True)

# Display results
print("\nCharacter Count (Descending Order):")
for category, count in sorted_result:
    print(f"{category}: {count}")
    
    #output:
    #Enter a paragraph:     
    #Hello World! 123
    #Character Count (Descending Order):
    #Lowercase Letters: 8
    #Uppercase Letters: 2
    #Digits: 3
    #Spaces: 2
    #Special Characters: 1