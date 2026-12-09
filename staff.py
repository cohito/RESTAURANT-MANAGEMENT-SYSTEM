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

    def update_position(self, new_position):
        self.position = new_position
        return f"Position updated for {self.name}."
    

# Import Staff class
from staff import Staff

# Create a staff member
staff1 = Staff("Jean", "Chef", 2500)

# Display staff details
print(staff1)

# Update staff salary
staff1.update_salary(2800)

# Update staff position
staff1.update_position("Head Chef")

# Display updated positiondetails
print(staff1)