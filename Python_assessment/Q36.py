"""Create an ATM simulation program that repeatedly asks for PIN validation 
and locks the account after three invalid attempts."""

# ATM simulation program for PIN validation
correct_pin = "1234"
attempts = 0
max_attempts = 3
while attempts < max_attempts:
    entered_pin = input("Enter your PIN: ")
    if entered_pin == correct_pin:
        print("PIN validated successfully. Access granted.")
        break
    else:
        attempts += 1
        print(f"Invalid PIN. Attempt {attempts} of {max_attempts}.")
        if attempts == max_attempts:
            print("Account locked due to too many invalid attempts. Please contact the bank.")  
            
            
#output:
#Enter your PIN: 1111
#Invalid PIN. Attempt 1 of 3.
#Enter your PIN: 2222
#Invalid PIN. Attempt 2 of 3.
#Enter your PIN: 3333
#Invalid PIN. Attempt 3 of 3.
#Account locked due to too many invalid attempts. Please contact the bank.
    