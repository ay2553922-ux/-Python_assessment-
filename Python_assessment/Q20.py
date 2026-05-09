"""Create a file processing program that handles file not 
found errors and counts total words, lines, and characters in a text file."""

# File processing program to count words, lines, and characters
filename = input("Enter the filename: ")
try:
    with open(filename, 'r') as file:
        text = file.read()
        
        # Count lines
        lines = text.splitlines()
        num_lines = len(lines)
        
        # Count words
        words = text.split()
        num_words = len(words)
        
        # Count characters
        num_characters = len(text)
        
        # Display results
        print(f"Total Lines: {num_lines}")
        print(f"Total Words: {num_words}")
        print(f"Total Characters: {num_characters}")
except FileNotFoundError:
    print("Error: File not found. Please check the filename and try again.")
#output:
#Enter the filename: sample.txt
#Total Lines: 5
#Total Words: 20
#Total Characters: 100
