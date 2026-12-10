"""Order module for the Restaurant Management System."""

from datetime import datetime

# The only statuses an order is allowed to have, in the order they happen.
VALID_STATUSES = ("Pending", "Preparing", "Served", "Paid")


class Order:
    """Represent a customer's order and the menu items in it."""

    def __init__(self, order_id, customer):
        """Create an empty order for a customer."""
        self.order_id = order_id
        self.customer = customer
        self.items = []  # Each entry is a MenuItem; repeats mean quantity.
        self.status = "Pending"
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M")

    def add_item(self, menu_item, quantity=1):
        """Add a menu item to the order a given number of times."""
        if not menu_item.available:
            raise ValueError(f"{menu_item.name} is sold out.")
        if quantity < 1:
            raise ValueError("Quantity must be at least 1.")
        for _ in range(quantity):
            self.items.append(menu_item)

    def remove_item(self, menu_item):
        """Remove one portion of a menu item; return True if it was found."""
        if menu_item in self.items:
            self.items.remove(menu_item)
            return True
        return False

    def get_item_counts(self):
        """Return a dict mapping each MenuItem to how many were ordered."""
        counts = {}
        for item in self.items:
            counts[item] = counts.get(item, 0) + 1
        return counts

    def calculate_total(self):
        """Return the total price of all items in the order."""
        total = 0.0
        for item in self.items:
            total += item.price
        return total

    def update_status(self, new_status):
        """Change the status; it must be one of VALID_STATUSES."""
        if new_status not in VALID_STATUSES:
            raise ValueError(f"Status must be one of: "
                             f"{', '.join(VALID_STATUSES)}")
        self.status = new_status

    def display_order(self):
        """Print the order with quantities and line totals."""
        print(f"\nOrder #{self.order_id} for {self.customer.name}"
              f" - {self.status}")
        if not self.items:
            print("  (no items yet)")
            return
        for item, qty in self.get_item_counts().items():
            print(f"  {qty} x {item.name:<22} €{item.price * qty:>7.2f}")
        print(f"  {'Subtotal':<26} €{self.calculate_total():>7.2f}")


if __name__ == "__main__":
    # Quick manual test: runs only when this file is executed directly.
    from customer import Customer
    from menu_item import MenuItem

    order = Order(101, Customer("C001", "John", "0712345678"))
    order.add_item(MenuItem(1, "Chicken", 9.5, "Main Course"), 2)
    order.add_item(MenuItem(2, "Juice", 3.0, "Drinks"))
    order.display_order()
