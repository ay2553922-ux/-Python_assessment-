"""Create a program that copies contents from one file to another and displays the total number of words copied."""

# File copying program to count total words copied
source_file = input("Enter the source filename: ")
destination_file = input("Enter the destination filename: ")
try:
    with open(source_file, 'r') as src:
        content = src.read()
        word_count = len(content.split())
        
    with open(destination_file, 'w') as dest:
        dest.write(content)
        
    print(f"Total words copied: {word_count}")
except FileNotFoundError:
    print("Error: Source file not found. Please check the filename and try again.")
#output:
#Enter the source filename: source.txt
#Enter the destination filename: destination.txt
#Total words copied: 150
