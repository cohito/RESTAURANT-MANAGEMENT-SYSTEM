# main.py

# Import the necessary classes from other files
from customer import Customer
from bill import Bill
from order import Order
from staff import Staff
from menu_item import MenuItem




def main():
    # Display the restaurant system welcome message
    print("================================")
    print("   RESTAURANT MANAGEMENT SYSTEM")
    print("================================")

    # Display the main menu
    print("\n1. Manage Restaurant")
    print("2. Generate Bill")
    print("3. Exit")

    # Ask the user to select an option
    choice = input("\nEnter your choice: ")

    if choice == "1":
        print("Restaurant management selected.")

    elif choice == "2":
        print("Bill generation selected.")

    elif choice == "3":
        print("Thank you for using our system!")

    else:
        print("Invalid choice. Please try again.")


# Run the program
if __name__ == "__main__":
    main()