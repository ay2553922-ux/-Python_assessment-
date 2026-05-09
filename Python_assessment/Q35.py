"""Develop a contact management system using list and dictionary where users can add, 
update, search, and delete contacts."""

# Contact Management System
contacts = {}
while True:
    print("\n===== Contact Management System =====")
    print("1. Add Contact")
    print("2. Update Contact")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Display All Contacts")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    # Add Contact
    if choice == 1:
        name = input("Enter contact name: ")
        phone = input("Enter contact phone number: ")
        contacts[name] = phone
        print("Contact added successfully.")

    # Update Contact
    elif choice == 2:
        name = input("Enter contact name to update: ")

        if name in contacts:
            new_phone = input("Enter new phone number: ")
            contacts[name] = new_phone
            print("Contact updated successfully.")
        else:
            print("Contact not found.")

    # Search Contact
    elif choice == 3:
        name = input("Enter contact name to search: ")

        if name in contacts:
            print(f"Contact Found: {name} - {contacts[name]}")
        else:
            print("Contact not found.")

    # Delete Contact
    elif choice == 4:
        name = input("Enter contact name to delete: ")

        if name in contacts:
            del contacts[name]
            print("Contact deleted successfully.")
        else:
            print("Contact not found.")

    # Display All Contacts
    elif choice == 5:
        if contacts:
            print("\nAll Contacts:")
            for name, phone in contacts.items():
                print(f"{name} - {phone}")
        else:
            print("No contacts available.")

    # Exit
    elif choice == 6:
        print("Exiting the program. Goodbye!")
        break

    else:
        print("Invalid choice. Please select between 1 and 6.")
        
        #output:
        #===== Contact Management System =====
        #1. Add Contact
        #2. Update Contact
        #3. Search Contact
        #4. Delete Contact
        #5. Display All Contacts
        #6. Exit
        #Enter your choice: 1
        #Enter contact name: John Doe
        #Enter contact phone number: 1234567890
        #Contact added successfully.
        #        #===== Contact Management System =====
        #1. Add Contact
        #2. Update Contact
        #3. Search Contact
        #4. Delete Contact      
        #5. Display All Contacts
        #6. Exit
        #Enter your choice: 5
        #All Contacts:
        #John Doe - 1234567890
        #        #===== Contact Management System =====
        #1. Add Contact
        #2. Update Contact
        #3. Search Contact
        #4. Delete Contact
        #5. Display All Contacts
        #6. Exit
        #Enter your choice: 3
        #Enter contact name to search: John Doe
        #Contact Found: John Doe - 1234567890
        #        #===== Contact Management System =====
        #1. Add Contact
        #2. Update Contact
        #3. Search Contact
        #4. Delete Contact
        #5. Display All Contacts
        #6. Exit
        #Enter your choice: 4
        #Enter contact name to delete: John Doe     
        #Contact deleted successfully.
        #        #===== Contact Management System =====
        #1. Add Contact
        #2. Update Contact
        #3. Search Contact
        #4. Delete Contact  
        #5. Display All Contacts
        #6. Exit
        #Enter your choice: 5
        #No contacts available. 
        