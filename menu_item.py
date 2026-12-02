class MenuItem:
    """
    Represents an individual food or drink item
    available on the restaurant menu.
    """

    def __init__(self, item_id, name, price, category):
        # Store the details of the menu item
        self.item_id = item_id
        self.name = name
        self.price = price
        self.category = category
        self.available = True

    def get_name(self):
        """Return the name of the menu item."""
        return self.name

    def update_price(self, new_price):
        """Update the price of a menu item."""
        if new_price > 0:
            self.price = new_price
            print("Price updated successfully.")
        else:
            print("Price must be greater than zero.")

    def change_availability(self, status):
        """Change whether an item is available."""
        self.available = status

    def display_item(self):
        """Display menu item information."""
        print("\n--- MENU ITEM ---")
        print("ID:", self.item_id)
        print("Name:", self.name)
        print("Price: €", self.price)
        print("Category:", self.category)

        if self.available:
            print("Availability: Available")
        else:
            print("Availability: Not available")

# Create a sample menu item
item1 = MenuItem(1, "Chicken", 8.50, "Main Course")

# Display the item
item1.display_item()

# Update the price
item1.update_price(9.50)

# Display the updated information
item1.display_item()