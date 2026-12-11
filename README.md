# Restaurant Management System

A menu-driven Python application for **Jikoni Afrika**, a small restaurant
serving dishes from across Africa: Kenyan nyama choma, West African jollof,
Ethiopian doro wat and more.
Staff can view and edit the menu, take customer orders, print itemised bills
with tax, and keep records of customers and employees. All data is stored in
CSV files, so it is kept between runs.

Built for the B100 *Introduction to Computer Programming with Python* module.

## Key features

- **Menu management**: view the menu by category with descriptions and
  dietary tags (Vegan, Spicy, Halal...), add items, change prices, and mark
  items as sold out or available again.
- **Order taking**: enter a customer, add items with quantities, and get a
  running order.
- **Billing**: itemised bill with subtotal, 7% tax and total. Paid bills are
  saved to `data/bills.csv`.
- **Customers and staff**: customers are recognised by phone number, and
  staff can be listed and added.
- **Persistent data**: the menu, customers and staff are loaded from CSV at
  start-up and saved on exit.
- **Input validation**: invalid numbers, unknown item IDs, sold-out items and
  missing or damaged data files are handled without crashing.
- **Optional web interface** (`app.py`): the same classes behind a Flask site
  that runs on localhost or Vercel, with a live order summary, quantity
  steppers, clear error messages, a printable receipt and a sales dashboard.
  It works on phones and desktops.

## Project structure

```
RESTAURANT-MANAGEMENT-SYSTEM/
├── main.py           # Entry point: menu-driven terminal program
├── restaurant.py     # Restaurant class: holds all data, reads/writes CSV files
├── menu_item.py      # MenuItem class: a dish or drink
├── customer.py       # Customer class: customer details
├── order.py          # Order class: items ordered by a customer
├── bill.py           # Bill class: tax, totals, printing and saving bills
├── staff.py          # Staff class: employee records
├── app.py            # Optional Flask web interface (localhost / Vercel)
├── templates/        # HTML templates for the web interface
├── static/           # CSS and JavaScript for the web interface
├── data/
│   ├── menu.csv      # Sample menu
│   ├── customers.csv # Sample customers
│   └── staff.csv     # Sample staff
├── requirements.txt  # Only needed for the web interface (Flask)
├── requirements-dev.txt # Test tools: pytest and Playwright
├── tests/            # Playwright browser tests
└── README.md
```

## Class overview

| Class | Module | Responsibility | Main methods |
|-------|--------|----------------|--------------|
| `Restaurant` | `restaurant.py` | Holds the menu, customers and staff, and handles CSV file I/O | `load_data`, `save_data`, `add_menu_item`, `find_menu_item`, `get_menu_by_category`, `find_or_create_customer`, `new_order_id` |
| `MenuItem` | `menu_item.py` | A dish or drink with price, category, availability, description and tags | `get_name`, `update_price`, `change_availability`, `display_item`, `to_csv_row`, `from_csv_row` |
| `Customer` | `customer.py` | A customer's ID, name and phone | `display_info`, `update_phone`, `update_name`, `to_csv_row`, `from_csv_row` |
| `Order` | `order.py` | A customer's list of ordered items and its status | `add_item`, `remove_item`, `get_item_counts`, `calculate_total`, `update_status`, `display_order` |
| `Bill` | `bill.py` | Tax and totals for an order | `calculate_subtotal`, `calculate_tax`, `calculate_total`, `set_tax_rate`, `print_bill`, `save_to_file` |
| `Staff` | `staff.py` | An employee's position and salary | `update_salary`, `update_position`, `to_csv_row`, `from_csv_row` |

A `Restaurant` holds many `MenuItem`, `Customer` and `Staff` objects. An `Order`
belongs to one `Customer` and contains many `MenuItem`s. A `Bill` is created
for one `Order`.

## Installation

Requires **Python 3.8 or newer**. The terminal program uses only the
standard library.

```bash
git clone https://github.com/cohito/RESTAURANT-MANAGEMENT-SYSTEM.git
cd RESTAURANT-MANAGEMENT-SYSTEM
```

## Running the program

```bash
python main.py
```

On Windows, use `py main.py` if `python` is not recognised.

Each class file can also be run on its own (for example `python order.py`)
to try out that class with sample data.

## Example usage

```
================================
   RESTAURANT MANAGEMENT SYSTEM
   Jikoni Afrika
================================

1. View menu
2. Take a new order
3. Add a menu item
4. Edit a menu item
5. View / add staff
6. View customers
0. Save and exit

Enter your choice: 2
Customer name: Wanjiru Kamau
Customer phone: 0700111222
...
Enter item IDs to add. Enter 0 when the order is complete.
Item ID: abc
Please enter a whole number.
Item ID: 9
Quantity: 1
Could not add item: Bobotie is sold out.
Item ID: 6
Quantity: 2
Added 2 x Jollof Rice & Chicken.
Item ID: 15
Quantity: 2
Added 2 x Kenyan Chai.
Item ID: 0

============ CUSTOMER BILL ============
Order #1  2026-12-10 11:05
Customer: Wanjiru Kamau
---------------------------------------
 2 x Jollof Rice & Chicken      €  28.00
 2 x Kenyan Chai                €   6.00
---------------------------------------
Subtotal:                      €  34.00
Tax (7%):                      €   2.38
TOTAL:                         €  36.38
=======================================
Thank you for dining with us!
Mark as paid and save the bill? (y/n): y
Bill saved to bills.csv.
```

## Optional: web interface

### On localhost

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
python app.py
```

Then open <http://127.0.0.1:5000> in a browser. Press `Ctrl+C` to stop.

### On Vercel

1. Install the Vercel CLI: `npm install -g vercel` (needs Node.js).
2. From the project folder, run `vercel` and log in. Accept the defaults;
   Vercel detects the Flask `app` in `app.py` and installs `requirements.txt`.
3. Run `vercel --prod` to publish to the production URL.

Alternatively, import the GitHub repository at <https://vercel.com/new>.

**Limitation:** Vercel's file system is read-only, so the web version saves
bills to `/tmp`. That data is lost whenever the server restarts. A real
deployment would need a database.

## Automated browser tests

`tests/test_web_ui.py` holds 13 end-to-end tests written with
[Playwright](https://playwright.dev/python/) and pytest. Each test opens the
web interface in a real browser, clicks and types like a user, and checks
what appears on screen. The menu, live totals and tax, the receipt, error
messages, the sales page and the phone layout are all covered.

The tests start their own copy of the website, so nothing else needs to be
running, and they save bills to a temporary file, so `data/` is never
changed.

```bash
pip install -r requirements-dev.txt
pytest --browser-channel msedge     # uses the installed Microsoft Edge
```

Without Edge, run `playwright install chromium` once and then just `pytest`.
Screenshots of each step are saved to `tests/screenshots/`.

## Data files

| File | Contents |
|------|----------|
| `data/menu.csv` | `item_id,name,price,category,available,description,tags` (tags separated by `;`) |
| `data/customers.csv` | `customer_id,name,phone` |
| `data/staff.csv` | `staff_id,name,position,salary` |
| `data/bills.csv` | Created automatically when the first bill is saved |

## Author

**cohito**: [github.com/cohito](https://github.com/cohito)
