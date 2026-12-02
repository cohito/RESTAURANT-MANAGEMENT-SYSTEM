class Bill:
    """
    Represents a customer's bill in the restaurant.
    Calculates subtotal, tax and total amount payable.
    """

    def __init__(self, order, tax_rate=0.0):
        # Store the order and tax rate
        self.order = order
        self.tax_rate = tax_rate

        # Initialise bill amounts
        self.subtotal = 0.0
        self.tax_amount = 0.0
        self.total = 0.0

    # Calculate the subtotal from the order
    def calculate_subtotal(self):
        self.subtotal = self.order.calculate_total()
        return self.subtotal

    # Calculate the tax amount
    def calculate_tax(self):
        self.calculate_subtotal()
        self.tax_amount = self.subtotal * self.tax_rate
        return self.tax_amount

    # Calculate the final amount payable
    def calculate_total(self):
        self.calculate_subtotal()
        self.calculate_tax()
        self.total = self.subtotal + self.tax_amount
        return self.total

    # Change the tax rate
    def set_tax_rate(self, tax_rate):
        if tax_rate < 0:
            raise ValueError("Tax rate cannot be negative.")

        self.tax_rate = tax_rate

    # Display the customer's bill
    def print_bill(self):
        self.calculate_total()

        print("\n========== CUSTOMER BILL ==========")
        print(f"Subtotal: €{self.subtotal:.2f}")
        print(f"Tax:      €{self.tax_amount:.2f}")
        print("-----------------------------------")
        print(f"TOTAL:    €{self.total:.2f}")
        print("===================================")
        print("Thank you for dining with us!")

# Test the Bill class
if __name__ == "__main__":
    print("Bill class loaded successfully!")