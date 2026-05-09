"""Develop a frequency counter that stores occurrence of each word 
from a paragraph into a dictionary and displays the most repeated word."""

# Frequency Counter for Words in a Paragraph
# Input paragraph from user
paragraph = input("Enter a paragraph:\n")
# Initialize an empty dictionary to store word frequencies
word_frequency = {}
# Split the paragraph into words and count frequencies
for word in paragraph.split():
    word = word.lower()  # Convert to lowercase for uniformity
    if word in word_frequency:
        word_frequency[word] += 1
    else:
        word_frequency[word] = 1
# Find the most repeated word
most_repeated_word = max(word_frequency, key=word_frequency.get)
# Display the most repeated word and its frequency
print(f"\nMost repeated word: '{most_repeated_word}' with frequency: {word_frequency[most_repeated_word]}")
#output:
#Enter a paragraph:
#This is a test. This test is only a test.
#Most repeated word: 'test.' with frequency: 3  
