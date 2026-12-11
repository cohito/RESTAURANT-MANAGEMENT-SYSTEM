"""Staff module for the Restaurant Management System."""


class Staff:
    """Represent an employee of the restaurant."""

    # Initialize staff details
    def __init__(self, staff_id, name, position, salary):
        self.staff_id = staff_id
        self.name = name
        self.position = position
        self.salary = salary

    # Display staff information
    def __str__(self):
        return (f"Staff: {self.name}, Position: {self.position}, "
                f"Salary: €{self.salary}")

    # Update staff salary
    def update_salary(self, new_salary):
        self.salary = new_salary
        return f"Salary updated for {self.name}."

    # Update staff position
    def update_position(self, new_position):
        self.position = new_position
        return f"Position updated for {self.name}."

    # Turn the staff member into a row for the CSV file
    def to_csv_row(self):
        return [self.staff_id, self.name, self.position, self.salary]

    # Build a staff member from a row read from the CSV file
    @classmethod
    def from_csv_row(cls, row):
        return cls(row["staff_id"], row["name"], row["position"],
                   float(row["salary"]))


if __name__ == "__main__":
    # Create a staff member
    staff1 = Staff("S001", "Jean", "Chef", 2500)

    # Display staff details
    print(staff1)

    # Update staff salary
    staff1.update_salary(2800)

    # Update staff position
    staff1.update_position("Head Chef")

    # Display updated details
    print(staff1)
