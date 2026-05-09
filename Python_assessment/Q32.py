"""Write a Python program that validates user age for voting eligibility 
and handles invalid numeric and non-numeric inputs gracefully."""

# Program to validate user age for voting eligibility
while True:
    age_input = input("Enter your age: ")

    # Check if input is numeric
    if age_input.isdigit():
        age = int(age_input)

        # Check voting eligibility
        if age >= 18:
            print("You are eligible to vote.")
        else:
            print("You are not eligible to vote.")
        break
    else:
        print("Invalid input. Please enter a numeric value for age.")
        
#output:
#Enter your age: twenty
#Invalid input. Please enter a numeric value for age.
#Enter your age: 17
#You are not eligible to vote.
#Enter your age: 18
#You are eligible to vote.
