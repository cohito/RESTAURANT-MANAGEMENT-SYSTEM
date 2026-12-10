"""Menu-driven entry point for the Restaurant Management System.

Run with:  python main.py
"""

from bill import Bill
from order import Order
from restaurant import RESTAURANT_NAME, Restaurant
from staff import Staff

TAX_RATE = 0.07  # 7% tax added to every bill; change to match local rules.


# ---------- input helpers (exception handling for user input) ----------

def ask_int(prompt, minimum=None):
    """Keep asking until the user enters a whole number >= minimum."""
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")
            continue
        if minimum is not None and value < minimum:
            print(f"Please enter a number of at least {minimum}.")
            continue
        return value


def ask_float(prompt):
    """Keep asking until the user enters a number greater than zero."""
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("Please enter a number, e.g. 9.50.")
            continue
        if value <= 0:
            print("The number must be greater than zero.")
            continue
        return value


def ask_text(prompt):
    """Keep asking until the user enters some non-empty text."""
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("This field cannot be empty.")


# ---------- menu actions ----------

def show_menu(restaurant):
    """Print the menu grouped by category."""
    if not restaurant.menu:
        print("The menu is empty.")
        return
    for category, items in restaurant.get_menu_by_category().items():
        print(f"\n-- {category} --")
        for item in items:
            item.display_item()


def take_order(restaurant):
    """Create an order, add items to it, then print and save the bill."""
    name = ask_text("Customer name: ")
    phone = ask_text("Customer phone: ")
    customer = restaurant.find_or_create_customer(name, phone)
    order = Order(restaurant.new_order_id(), customer)

    show_menu(restaurant)
    print("\nEnter item IDs to add. Enter 0 when the order is complete.")
    while True:
        item_id = ask_int("Item ID: ", minimum=0)
        if item_id == 0:
            break
        try:
            item = restaurant.find_menu_item(item_id)
            quantity = ask_int("Quantity: ", minimum=1)
            order.add_item(item, quantity)
            print(f"Added {quantity} x {item.name}.")
        except (KeyError, ValueError) as error:
            # KeyError: unknown ID; ValueError: item is sold out.
            print(f"Could not add item: {error}")

    if not order.items:
        print("Order cancelled: no items were added.")
        return

    bill = Bill(order, TAX_RATE)
    bill.print_bill()
    if input("Mark as paid and save the bill? (y/n): ").lower() == "y":
        order.update_status("Paid")
        try:
            bill.save_to_file(restaurant.bills_path())
            print("Bill saved to bills.csv.")
        except OSError as error:
            print(f"Could not save the bill: {error}")


def add_menu_item(restaurant):
    """Ask for details and add a new dish or drink to the menu."""
    name = ask_text("Item name: ")
    price = ask_float("Price (€): ")
    category = ask_text("Category (e.g. Starters, Mains, Drinks): ")
    description = input("Short description (optional): ").strip()
    tags_text = input("Tags separated by commas, e.g. Vegetarian, Spicy "
                      "(optional): ")
    tags = [tag.strip() for tag in tags_text.split(",") if tag.strip()]
    item = restaurant.add_menu_item(name, price, category, description, tags)
    print(f"Added '{item.name}' with ID {item.item_id}.")


def edit_menu_item(restaurant):
    """Change the price or availability of an existing menu item."""
    show_menu(restaurant)
    try:
        item = restaurant.find_menu_item(ask_int("\nItem ID to edit: "))
    except KeyError as error:
        print(error)
        return
    print("1. Change price\n2. Mark as sold out\n3. Mark as available")
    choice = input("Choice: ").strip()
    if choice == "1":
        item.update_price(ask_float("New price (€): "))
        print("Price updated.")
    elif choice == "2":
        item.change_availability(False)
        print(f"{item.name} is now sold out.")
    elif choice == "3":
        item.change_availability(True)
        print(f"{item.name} is now available.")
    else:
        print("Invalid choice.")


def manage_staff(restaurant):
    """List staff and optionally add a new staff member."""
    for member in restaurant.staff.values():
        print(member)
    if input("\nAdd a staff member? (y/n): ").lower() == "y":
        staff_id = f"S{len(restaurant.staff) + 1:03d}"
        member = Staff(staff_id, ask_text("Name: "), ask_text("Position: "),
                       ask_float("Monthly salary (€): "))
        restaurant.staff[staff_id] = member
        print(f"Added {member}")


def show_customers(restaurant):
    """List all known customers."""
    if not restaurant.customers:
        print("No customers yet.")
    for customer in restaurant.customers.values():
        customer.display_info()


# ---------- main loop ----------

MENU_OPTIONS = {
    "1": ("View menu", show_menu),
    "2": ("Take a new order", take_order),
    "3": ("Add a menu item", add_menu_item),
    "4": ("Edit a menu item", edit_menu_item),
    "5": ("View / add staff", manage_staff),
    "6": ("View customers", show_customers),
}


def main():
    """Load data, run the menu loop until the user exits, then save."""
    restaurant = Restaurant(RESTAURANT_NAME)
    restaurant.load_data()

    print("================================")
    print("   RESTAURANT MANAGEMENT SYSTEM")
    print(f"   {restaurant.name}")
    print("================================")

    while True:
        print()
        for key, (label, _) in MENU_OPTIONS.items():
            print(f"{key}. {label}")
        print("0. Save and exit")

        choice = input("\nEnter your choice: ").strip()
        if choice == "0":
            break
        if choice in MENU_OPTIONS:
            MENU_OPTIONS[choice][1](restaurant)
        else:
            print("Invalid choice. Please enter a number from the list.")

    try:
        restaurant.save_data()
        print("Data saved. Thank you for using our system!")
    except OSError as error:
        print(f"Warning: data could not be saved: {error}")


if __name__ == "__main__":
    main()
