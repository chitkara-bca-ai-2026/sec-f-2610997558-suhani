inventory=["Notebook", "Pen", "Eraser", "Ruler"]

while True:
    print("=============================================")
    print("          INVENTORY CONTROL SYSTEM           ")
    print("=============================================")

    print("\nSelect an operation: ")
    print("1. View Inventory")
    print("2. Add Item")
    print("3. Remove Item")
    print("4. Sort Inventory")
    print("5. Exit")

    choice=int(input("\nEnter your choice (1-5): "))

    if choice==1:
        print("\n---- Current Inventory ----")
        for i in range (len(inventory)):
            print(f"{i+1}. {inventory[i]}")

    elif choice==2:
        item=input("Enter item name to add: ")
        inventory.append(item)
        print(f"[SUCCESS] {item} added to inventory.")

    elif choice==3:
        item=input("Enter item name to remove: ")

        if item in inventory:
            inventory.remove(item)
            print(f"[SUCCESS] {item} removed from inventory.")
        else:
            print("[ERROR] Item not found.")

    elif choice==4:
        inventory.sort()
        print("[SUCCESS] Inventory sorted alphabetically.")

        print("\nUpdated Inventory:")
        for i in range(len(inventory)):
            print(f"{i+1}. {inventory[i]}")

    elif choice==5:
        print("Goodbye!")
        break
    
    else:
        print("[ERROR] Invalid choice. Please enter 1-5.")