"""Menu item module for the Restaurant Management System."""


class MenuItem:
    """Represent a single food or drink item on the restaurant menu."""

    def __init__(self, item_id, name, price, category, available=True):
        """Create a menu item.

        Args:
            item_id (int): Unique number used to select the item.
            name (str): Name of the dish or drink.
            price (float): Price in euros; must be greater than zero.
            category (str): Menu section, e.g. "Main Course".
            available (bool): Whether the item can currently be ordered.
        """
        if price <= 0:
            raise ValueError("Price must be greater than zero.")
        self.item_id = item_id
        self.name = name
        self.price = price
        self.category = category
        self.available = available

    def get_name(self):
        """Return the name of the menu item."""
        return self.name

    def update_price(self, new_price):
        """Change the price, rejecting zero or negative values."""
        if new_price <= 0:
            raise ValueError("Price must be greater than zero.")
        self.price = new_price

    def change_availability(self, status):
        """Mark the item as available (True) or sold out (False)."""
        self.available = status

    def display_item(self):
        """Print the item as one line of the menu."""
        status = "" if self.available else " (sold out)"
        print(f"{self.item_id:>3}. {self.name:<25} €{self.price:>6.2f}"
              f"  [{self.category}]{status}")

    def to_csv_row(self):
        """Return the item as a list of values for writing to a CSV file."""
        return [self.item_id, self.name, f"{self.price:.2f}",
                self.category, self.available]

    @classmethod
    def from_csv_row(cls, row):
        """Build a MenuItem from a dictionary read by csv.DictReader."""
        return cls(int(row["item_id"]), row["name"], float(row["price"]),
                   row["category"], row["available"] == "True")


if __name__ == "__main__":
    # Quick manual test: runs only when this file is executed directly.
    item = MenuItem(1, "Chicken", 8.50, "Main Course")
    item.display_item()
    item.update_price(9.50)
    item.display_item()
