class Order:
    """
    Represents a customer's restaurant order.
    Keeps track of the ordered items and calculates the total cost.
    """

    def __init__(self, order_id, customer):
        # Store the order identification and customer details
        self.order_id = order_id
        self.customer = customer

        # Create an empty list to store ordered menu items
        self.items = []

        # Set the initial order status
        self.status = "Pending"

    def add_item(self, menu_item):
        """Add a menu item to the customer's order."""

        self.items.append(menu_item)
        print(f"{menu_item.name} added to order.")

    def remove_item(self, menu_item):
        """Remove a menu item from the order."""

        if menu_item in self.items:
            self.items.remove(menu_item)
            print(f"{menu_item.name} removed from order.")
        else:
            print("Item not found in order.")

    def calculate_total(self):
        """Calculate the total price of all ordered items."""

        total = 0

        for item in self.items:
            total += item.price

        return total

    def update_status(self, new_status):
        """Update the current order status."""

        self.status = new_status

    def display_order(self):
        """Display the order details."""

        print(f"Order ID: {self.order_id}")
        print(f"Status: {self.status}")

        print("Ordered Items:")

        for item in self.items:
            print(f"{item.name} - €{item.price}")

        print(f"Total: €{self.calculate_total():.2f}")

# Test the Order class
#  __name__ == "__main__":

# Import the MenuItem class
from menu_item import MenuItem

# Create a sample customer
from customer import Customer
customer = Customer(1, "John", "0712345678")

# Create sample menu items
item1 = MenuItem(1, "Chicken", 9.5, "Main Course")
item2 = MenuItem(2, "Juice", 3.0, "Drinks")

# Create an order
order = Order(101, customer)

     # Add items to the order
order.add_item(item1)
order.add_item(item2)

# Display the order
print(order.display_order())