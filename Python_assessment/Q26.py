"""Write a program to separate vowels and consonants from a sentence and store them in different lists."""

# Program to separate vowels and consonants from a sentence
# Input sentence
sentence = input("Enter a sentence: ")
# Lists to store vowels and consonants
vowels = []
consonants = []
# Define vowels
vowel_set = set('aeiouAEIOU')
# Separate vowels and consonants
for char in sentence:
    if char.isalpha():  # Check if the character is an alphabet
        if char in vowel_set:
            vowels.append(char)
        else:
            consonants.append(char)
# Display results
print("\nVowels in the sentence:")
print(vowels)
print("\nConsonants in the sentence:")
print(consonants)
#output:
#Enter a sentence: Hello World
#Vowels in the sentence:
#['e', 'o', 'o']
#Consonants in the sentence:
#['H', 'l', 'l', 'W', 'r', 'l', 'd']
