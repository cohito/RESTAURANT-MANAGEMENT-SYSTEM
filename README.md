# 🍽️ Restaurant Management System

A Python application for managing the day-to-day operations of a restaurant: menu items, customers, orders, staff, and billing.

## 📖 Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Usage](#usage)
- [Class Overview](#class-overview)
- [Example](#example)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [Author](#author)

## Overview
This project models the core parts of a restaurant using an object-oriented design. Each part of the business (menu, customers, orders, staff, bills) lives in its own module, which keeps the code easy to read, test, and extend.

## Features
- **Menu management:** create menu items with names, prices, and categories
- **Customer management:** store and manage customer details
- **Order handling:** create orders, add items, and track them
- **Staff management:** keep records of employees and their roles
- **Billing:** generate a bill for an order, including totals [and tax/discounts]

## Project Structure
```
RESTAURANT-MANAGEMENT-SYSTEM/
├── main.py        # Entry point of the application
├── menu_item.py   # MenuItem class: dishes and drinks
├── customer.py    # Customer class: customer details
├── order.py       # Order class: items ordered by a customer
├── staff.py       # Staff class: employee records
├── bill.py        # Bill class: calculates and prints the bill
└── README.md
```

## Getting Started

### Prerequisites
- Python 3.8 or higher ([download](https://www.python.org/downloads/))
- Git

### Installation
```bash
# Clone the repository
git clone https://github.com/cohito/RESTAURANT-MANAGEMENT-SYSTEM.git

# Move into the project folder
cd RESTAURANT-MANAGEMENT-SYSTEM
```

This project uses only the Python standard library [update this if you add dependencies], so no extra packages are needed.

## Usage
Run the application from the project folder:

```bash
python main.py
```

[Describe what happens when it runs, e.g. a menu of options in the terminal, or a demo that creates sample orders.]

## Class Overview
| Module | Class | Responsibility |
|--------|-------|----------------|
| `menu_item.py` | `MenuItem` | Represents a dish or drink with a name and price |
| `customer.py` | `Customer` | Holds customer information |
| `order.py` | `Order` | Links a customer to the menu items they ordered |
| `staff.py` | `Staff` | Represents a staff member and their role |
| `bill.py` | `Bill` | Calculates totals and produces the final bill |

## Example
```python
# Illustrative example: adjust to match your actual class signatures
from menu_item import MenuItem
from customer import Customer
from order import Order
from bill import Bill

pizza = MenuItem("Margherita Pizza", 9.50)
customer = Customer("Anna")

order = Order(customer)
order.add_item(pizza)

bill = Bill(order)
print(bill)
```

## Roadmap
- [ ] Save data to a file or database (JSON / SQLite)
- [ ] Table and reservation management
- [ ] Inventory tracking
- [ ] Sales reports
- [ ] Unit tests
- [ ] Graphical or web interface

## Contributing
Contributions and suggestions are welcome.
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/my-feature`)
3. Commit your changes (`git commit -m "Add my feature"`)
4. Push to the branch (`git push origin feature/my-feature`)
5. Open a Pull Request

## Author
**cohito**: [github.com/cohito](https://github.com/cohito)

