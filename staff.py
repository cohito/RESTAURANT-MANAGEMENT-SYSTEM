class Staff:

    # Initialize staff details
    def __init__(self, name, position, salary):
        self.name = name
        self.position = position
        self.salary = salary

    # Display staff information
    def __str__(self):
        return f"Staff: {self.name}, Position: {self.position}, Salary: €{self.salary}"

    # Update staff salary
    def update_salary(self, new_salary):
        self.salary = new_salary
        return f"Salary updated for {self.name}."

# Import Staff class
from staff import Staff

# Create a staff member
staff1 = Staff("Jean", "Chef", 2500)

# Display staff details
print(staff1)

# Update staff salary
staff1.update_salary(2800)

# Display updated details
print(staff1)