"""Develop a calculator program that handles division by zero, 
invalid inputs, and incorrect operations using multiple exception blocks."""

# Calculator with Exception Handling

while True:
    try:
        print("\n===== Simple Calculator =====")
        print("Operations: +  -  *  /")
        print("Type 'exit' to quit")

        op = input("Enter operation: ")

        if op.lower() == "exit":
            print("Exiting calculator. Goodbye!")
            break

        # Input numbers
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        # Perform operation
        if op == "+":
            print("Result:", num1 + num2)

        elif op == "-":
            print("Result:", num1 - num2)

        elif op == "*":
            print("Result:", num1 * num2)

        elif op == "/":
            try:
                result = num1 / num2
                print("Result:", result)
            except ZeroDivisionError:
                print("Error: Cannot divide by zero.")

        else:
            print("Error: Invalid operation entered.")

    except ValueError:
        print("Error: Invalid input! Please enter numeric values only.")

    except Exception as e:
        print("Unexpected error occurred:", e)
        
        #output:
        #===== Simple Calculator =====
        #Operations: +  -  *  /
        #Type 'exit' to quit
        #Enter operation: +
        #Enter first number: 10
        #Enter second number: 5
        #Result: 15.0
        #===== Simple Calculator =====
        #Operations: +  -  *  /
        #Type 'exit' to quit
        #Enter operation: /
        #Enter first number: 10
        #Enter second number: 0
        #Error: Cannot divide by zero.
        #===== Simple Calculator =====
        #Operations: +  -  *  /
        #Type 'exit' to quit
        #Enter operation: exit
        #Exiting calculator. Goodbye!