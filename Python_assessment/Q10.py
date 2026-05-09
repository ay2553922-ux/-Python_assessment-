"""Write a program to check whether a given string is 
a palindrome after removing spaces, punctuation marks, 
and converting all characters to lowercase."""

# Program to check palindrome ignoring spaces, punctuation, and case

import string

# Input string
text = input("Enter a string: ")

# Convert to lowercase
text = text.lower()

# Remove spaces and punctuation
cleaned_text = ""

for ch in text:
    if ch.isalnum():   # keeps only letters and digits
        cleaned_text += ch

# Check palindrome
if cleaned_text == cleaned_text[::-1]:
    print("The string is a Palindrome.")
else:
    print("The string is NOT a Palindrome.")
    
    #output:
    #Enter a string:
    #A man, a plan, a canal, Panama
    #The string is a Palindrome.
    