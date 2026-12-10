"""Bill module for the Restaurant Management System."""

import csv
import os


class Bill:
    """Calculate and present the amount a customer must pay for an order."""

    def __init__(self, order, tax_rate=0.0):
        """Create a bill for an order with a tax rate such as 0.07 (7%)."""
        self.order = order
        self.tax_rate = 0.0
        self.set_tax_rate(tax_rate)
        self.subtotal = 0.0
        self.tax_amount = 0.0
        self.total = 0.0

    def calculate_subtotal(self):
        """Return the order total before tax."""
        self.subtotal = self.order.calculate_total()
        return self.subtotal

    def calculate_tax(self):
        """Return the tax amount for the current subtotal."""
        self.calculate_subtotal()
        self.tax_amount = round(self.subtotal * self.tax_rate, 2)
        return self.tax_amount

    def calculate_total(self):
        """Return the final amount payable (subtotal plus tax)."""
        self.calculate_tax()
        self.total = round(self.subtotal + self.tax_amount, 2)
        return self.total

    def set_tax_rate(self, tax_rate):
        """Change the tax rate; it must be between 0 and 1."""
        if not 0 <= tax_rate <= 1:
            raise ValueError("Tax rate must be between 0 and 1.")
        self.tax_rate = tax_rate

    def print_bill(self):
        """Print an itemised bill to the screen."""
        self.calculate_total()
        print("\n========== CUSTOMER BILL ==========")
        print(f"Order #{self.order.order_id}  {self.order.created_at}")
        print(f"Customer: {self.order.customer.name}")
        print("-----------------------------------")
        for item, qty in self.order.get_item_counts().items():
            print(f"{qty} x {item.name:<20} €{item.price * qty:>7.2f}")
        print("-----------------------------------")
        tax_label = f"Tax ({self.tax_rate:.0%}):"
        # Labels are padded to 25 characters so the € signs line up with
        # the item lines above.
        print(f"{'Subtotal:':<25}€{self.subtotal:>7.2f}")
        print(f"{tax_label:<25}€{self.tax_amount:>7.2f}")
        print(f"{'TOTAL:':<25}€{self.total:>7.2f}")
        print("===================================")
        print("Thank you for dining with us!")

    def save_to_file(self, path):
        """Append this bill as one row of a CSV file, adding a header if new.

        Raises:
            OSError: if the file cannot be written (handled by the caller).
        """
        self.calculate_total()
        is_new_file = not os.path.exists(path)
        with open(path, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            if is_new_file:
                writer.writerow(["order_id", "date", "customer", "items",
                                 "subtotal", "tax", "total"])
            items = "; ".join(f"{qty}x {item.name}" for item, qty
                              in self.order.get_item_counts().items())
            writer.writerow([self.order.order_id, self.order.created_at,
                             self.order.customer.name, items,
                             f"{self.subtotal:.2f}", f"{self.tax_amount:.2f}",
                             f"{self.total:.2f}"])


if __name__ == "__main__":
    # Quick manual test: runs only when this file is executed directly.
    from customer import Customer
    from menu_item import MenuItem
    from order import Order

    test_order = Order(1, Customer("C001", "Anna", "0711222333"))
    test_order.add_item(MenuItem(1, "Margherita Pizza", 9.50, "Main"), 2)
    Bill(test_order, 0.07).print_bill()
