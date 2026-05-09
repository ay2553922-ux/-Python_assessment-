"""Store word frequencies from a text file into a dictionary 
and display the top five most frequently used words."""

# Function to count word frequencies in a file
def count_word_frequencies(filename):
    word_freq = {}
    try:
        with open(filename, 'r') as file:
            for line in file:
                words = line.split()
                for word in words:
                    word = word.lower()  # Convert to lowercase for uniformity
                    if word in word_freq:
                        word_freq[word] += 1
                    else:
                        word_freq[word] = 1
        return word_freq
    except FileNotFoundError:
        print("Error: File not found. Please check the filename and try again.")
        return None
# Function to display top five most frequently used words
def display_top_five(word_freq):
    if word_freq:
        sorted_words = sorted(word_freq.items(), key=lambda item: item[1], reverse=True)
        print("\nTop 5 most frequently used words:")
        for word, freq in sorted_words[:5]:
            print(f"{word}: {freq}")
# Main program
filename = input("Enter the filename: ")
frequencies = count_word_frequencies(filename)
if frequencies:
    display_top_five(frequencies)
#output:
#Enter the filename: sample.txt 
#Top 5 most frequently used words:
#the: 10
#and: 8
#to: 6
#of: 5
#a: 4
