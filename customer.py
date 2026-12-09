class Customer:
    """Represent a restaurant customer."""

    def __init__(self, customer_id, name, phone):
        self.customer_id = customer_id
        self.name = name
        self.phone = phone

    def display_info(self):
        """Display customer information"""
        print("Customer ID:", self.customer_id)
        print("Name:", self.name)
        print("Phone:", self.phone)

    def update_phone(self, new_phone):
        self.phone = new_phone

    def update_name(self, new_name):
        self.name = new_name


    class Customer:
      def _init_(self, customer_id, name, phone):
        self.customer_id = customer_id
        self.name = name
        self.phone = phone

    def _update_phone(self, new_phone):
        self.phone = new_phone

    


# --- TEST CODE ---
# This code sits on the very left edge (0 spaces) so it runs automatically
test_customer = Customer("C001", "Chelsea Ohito", "123-456-7890")
print("Original phone:", test_customer.phone)

test_customer._update_phone("987-654-3210")
print("Updated phone:", test_customer.phone)  

test_customer.update_name("Chelsea Ohito")
print("Updated name:", test_customer.name)