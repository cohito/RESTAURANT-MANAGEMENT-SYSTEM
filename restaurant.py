"""Restaurant module: holds all restaurant data and loads/saves CSV files."""

import csv
import os

from customer import Customer
from menu_item import MenuItem
from staff import Staff

# Name shown in the terminal program and on the website.
RESTAURANT_NAME = "Jikoni Afrika"

# Column headers for each CSV file, used when saving.
MENU_HEADER = ["item_id", "name", "price", "category", "available",
               "description", "tags"]
CUSTOMER_HEADER = ["customer_id", "name", "phone"]
STAFF_HEADER = ["staff_id", "name", "position", "salary"]


class Restaurant:
    """Manage the menu, customers and staff, and keep them in CSV files."""

    def __init__(self, name, data_dir="data"):
        """Create a restaurant whose data files live in data_dir."""
        self.name = name
        self.data_dir = data_dir
        self.menu = {}        # item_id -> MenuItem
        self.customers = {}   # customer_id -> Customer
        self.staff = {}       # staff_id -> Staff
        self.next_order_id = 1

    # ---------- file handling ----------

    def _path(self, filename):
        """Return the full path of a file inside the data folder."""
        return os.path.join(self.data_dir, filename)

    def _read_csv(self, filename):
        """Return the rows of a CSV file as dicts, or [] if it is missing."""
        try:
            with open(self._path(filename), newline="",
                      encoding="utf-8") as file:
                return list(csv.DictReader(file))
        except FileNotFoundError:
            print(f"Note: {filename} not found, starting with no records.")
            return []

    def _write_csv(self, filename, header, rows):
        """Write a header and rows to a CSV file, creating the folder."""
        os.makedirs(self.data_dir, exist_ok=True)
        with open(self._path(filename), "w", newline="",
                  encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(header)
            writer.writerows(rows)

    def load_data(self):
        """Load the menu, customers and staff from their CSV files.

        Rows with invalid values are skipped with a warning instead of
        stopping the program.
        """
        # (file name, class to build, dict to fill, attribute used as key)
        sources = [("menu.csv", MenuItem, self.menu, "item_id"),
                   ("customers.csv", Customer, self.customers, "customer_id"),
                   ("staff.csv", Staff, self.staff, "staff_id")]
        for filename, cls, store, key_name in sources:
            for line_no, row in enumerate(self._read_csv(filename), start=2):
                try:
                    record = cls.from_csv_row(row)
                except (KeyError, ValueError) as error:
                    print(f"Skipping line {line_no} of {filename}: {error}")
                    continue
                store[getattr(record, key_name)] = record
        self._load_next_order_id()

    def _load_next_order_id(self):
        """Continue order numbers after the last bill saved in bills.csv."""
        rows = self._read_csv_quietly("bills.csv")
        if rows:
            self.next_order_id = max(int(r["order_id"]) for r in rows) + 1

    def _read_csv_quietly(self, filename):
        """Like _read_csv, but without a message when the file is missing."""
        if not os.path.exists(self._path(filename)):
            return []
        return self._read_csv(filename)

    def save_data(self):
        """Save the menu, customers and staff back to their CSV files."""
        self._write_csv("menu.csv", MENU_HEADER,
                        [m.to_csv_row() for m in self.menu.values()])
        self._write_csv("customers.csv", CUSTOMER_HEADER,
                        [c.to_csv_row() for c in self.customers.values()])
        self._write_csv("staff.csv", STAFF_HEADER,
                        [s.to_csv_row() for s in self.staff.values()])

    def bills_path(self):
        """Return the path of the CSV file where paid bills are stored."""
        return self._path("bills.csv")

    # ---------- menu ----------

    def add_menu_item(self, name, price, category, description="",
                      tags=None):
        """Create a new menu item with the next free ID and return it."""
        new_id = max(self.menu, default=0) + 1
        item = MenuItem(new_id, name, price, category,
                        description=description, tags=tags)
        self.menu[new_id] = item
        return item

    def find_menu_item(self, item_id):
        """Return the menu item with this ID, or raise KeyError."""
        if item_id not in self.menu:
            raise KeyError(f"No menu item with ID {item_id}.")
        return self.menu[item_id]

    def get_menu_by_category(self):
        """Return a dict mapping each category to its list of items."""
        grouped = {}
        for item in self.menu.values():
            grouped.setdefault(item.category, []).append(item)
        return grouped

    # ---------- customers and orders ----------

    def find_or_create_customer(self, name, phone):
        """Return the customer with this phone number, creating one if new.

        Phone numbers are compared by their digits only, so "0712 345 678"
        and "0712345678" match. A returning customer's name is updated if
        it was typed differently this time.
        """
        digits = "".join(ch for ch in phone if ch.isdigit())
        for customer in self.customers.values():
            if "".join(ch for ch in customer.phone if ch.isdigit()) == digits:
                if customer.name != name:
                    customer.update_name(name)
                return customer
        new_id = f"C{len(self.customers) + 1:03d}"
        customer = Customer(new_id, name, phone)
        self.customers[new_id] = customer
        return customer

    def new_order_id(self):
        """Return the next order number and advance the counter."""
        order_id = self.next_order_id
        self.next_order_id += 1
        return order_id
