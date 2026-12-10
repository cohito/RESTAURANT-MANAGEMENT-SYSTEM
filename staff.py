"""Staff module for the Restaurant Management System."""


class Staff:
    """Represent an employee of the restaurant."""

    def __init__(self, staff_id, name, position, salary):
        """Create a staff member with an ID, name, job title and salary."""
        self.staff_id = staff_id
        self.name = name
        self.position = position
        self.salary = salary

    def __str__(self):
        """Return a readable one-line description of the staff member."""
        return (f"{self.staff_id}: {self.name}, {self.position}, "
                f"€{self.salary:,.2f}/month")

    def update_salary(self, new_salary):
        """Change the monthly salary; it cannot be negative."""
        if new_salary < 0:
            raise ValueError("Salary cannot be negative.")
        self.salary = new_salary

    def update_position(self, new_position):
        """Change the staff member's job title."""
        self.position = new_position

    def give_raise(self, percent):
        """Increase the salary by a percentage and return the new salary."""
        if percent <= 0:
            raise ValueError("Raise percentage must be positive.")
        self.salary = round(self.salary * (1 + percent / 100), 2)
        return self.salary

    def to_csv_row(self):
        """Return the staff member as a list of values for a CSV file."""
        return [self.staff_id, self.name, self.position, f"{self.salary:.2f}"]

    @classmethod
    def from_csv_row(cls, row):
        """Build a Staff object from a dictionary read by csv.DictReader."""
        return cls(row["staff_id"], row["name"], row["position"],
                   float(row["salary"]))


if __name__ == "__main__":
    # Quick manual test: runs only when this file is executed directly.
    chef = Staff("S001", "Jean", "Chef", 2500)
    chef.update_position("Head Chef")
    chef.give_raise(10)
    print(chef)
