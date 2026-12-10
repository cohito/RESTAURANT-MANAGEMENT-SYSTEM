"""Customer module for the Restaurant Management System."""


class Customer:
    """Represent a restaurant customer."""

    def __init__(self, customer_id, name, phone):
        """Create a customer with an ID, a name and a phone number."""
        self.customer_id = customer_id
        self.name = name
        self.phone = phone

    def display_info(self):
        """Print the customer's details."""
        print(f"{self.customer_id}: {self.name} ({self.phone})")

    def update_phone(self, new_phone):
        """Change the phone number; it must contain at least 7 digits."""
        digits = [ch for ch in new_phone if ch.isdigit()]
        if len(digits) < 7:
            raise ValueError("Phone number must contain at least 7 digits.")
        self.phone = new_phone

    def update_name(self, new_name):
        """Change the customer's name; it cannot be empty."""
        if not new_name.strip():
            raise ValueError("Name cannot be empty.")
        self.name = new_name.strip()

    def to_csv_row(self):
        """Return the customer as a list of values for a CSV file."""
        return [self.customer_id, self.name, self.phone]

    @classmethod
    def from_csv_row(cls, row):
        """Build a Customer from a dictionary read by csv.DictReader."""
        return cls(row["customer_id"], row["name"], row["phone"])


if __name__ == "__main__":
    # Quick manual test: runs only when this file is executed directly.
    test_customer = Customer("C001", "Chelsea Ohito", "123-456-7890")
    test_customer.update_phone("987-654-3210")
    test_customer.display_info()
