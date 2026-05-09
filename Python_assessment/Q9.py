"""Develop a dictionary-based inventory management system where 
users can add products, update quantity, search products, and display low-stock items."""


# Dictionary-based Inventory Management System

inventory = {}

while True:
    print("\n===== Inventory Management System =====")
    print("1. Add Product")
    print("2. Update Quantity")
    print("3. Search Product")
    print("4. Display Low Stock Items")
    print("5. Display All Products")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    # Add Product
    if choice == 1:
        pid = input("Enter Product ID: ")
        name = input("Enter Product Name: ")
        quantity = int(input("Enter Quantity: "))

        inventory[pid] = {"name": name, "quantity": quantity}
        print("Product added successfully.")

    # Update Quantity
    elif choice == 2:
        pid = input("Enter Product ID to update: ")

        if pid in inventory:
            new_qty = int(input("Enter new quantity: "))
            inventory[pid]["quantity"] = new_qty
            print("Quantity updated successfully.")
        else:
            print("Product not found.")

    # Search Product
    elif choice == 3:
        pid = input("Enter Product ID to search: ")

        if pid in inventory:
            product = inventory[pid]
            print("Product Found:")
            print("Name:", product["name"])
            print("Quantity:", product["quantity"])
        else:
            print("Product not found.")

    # Display Low Stock Items
    elif choice == 4:
        threshold = int(input("Enter low stock threshold: "))
        found = False

        print("\nLow Stock Items:")

        for pid, product in inventory.items():
            if product["quantity"] < threshold:
                print(f"ID: {pid} | Name: {product['name']} | Qty: {product['quantity']}")
                found = True

        if not found:
            print("No low stock items found.")

    # Display All Products
    elif choice == 5:
        if inventory:
            print("\nAll Products:")
            for pid, product in inventory.items():
                print(f"ID: {pid} | Name: {product['name']} | Qty: {product['quantity']}")
        else:
            print("Inventory is empty.")

    # Exit
    elif choice == 6:
        print("Exiting system. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")
        
        #output:
        #===== Inventory Management System =====
        #1. Add Product
        #2. Update Quantity
        #3. Search Product
        #4. Display Low Stock Items
        #5. Display All Products
        #6. Exit
        #Enter your choice: 1
        #Enter Product ID: P001
        #Enter Product Name: Widget
        #Enter Quantity: 50
        #Product added successfully.
        #        #===== Inventory Management System =====
        #1. Add Product
        #2. Update Quantity
        #3. Search Product
        #4. Display Low Stock Items
        #5. Display All Products
        #6. Exit
        #Enter your choice: 5
        #All Products:
        #ID: P001 | Name: Widget | Qty: 50
        