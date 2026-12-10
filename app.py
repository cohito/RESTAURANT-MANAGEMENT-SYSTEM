"""Optional web interface for the Restaurant Management System.

It reuses the same classes as the terminal program (main.py).

Run locally:   python app.py   then open http://127.0.0.1:5000
Deploy:        vercel deploy   (Vercel finds the Flask "app" object here)
"""

import csv
import os

from flask import Flask, render_template, request

from bill import Bill
from order import Order
from restaurant import RESTAURANT_NAME, Restaurant

TAX_RATE = 0.07
MAX_QUANTITY = 20  # Largest quantity of one dish allowed in a single order.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Vercel's file system is read-only apart from /tmp, and /tmp is wiped
# whenever the server restarts, so saved bills there are only temporary.
if os.environ.get("VERCEL"):
    BILLS_PATH = "/tmp/bills.csv"
else:
    BILLS_PATH = os.path.join(BASE_DIR, "data", "bills.csv")

app = Flask(__name__)
restaurant = Restaurant(RESTAURANT_NAME, os.path.join(BASE_DIR, "data"))
restaurant.load_data()


@app.context_processor
def shared_template_values():
    """Make the restaurant name and tax rate available to every page."""
    return {"restaurant_name": restaurant.name, "tax_rate": TAX_RATE}


def render_menu(form=None, error=None, status=200):
    """Render the ordering page, refilling the form after an error."""
    return render_template("index.html",
                           menu=restaurant.get_menu_by_category(),
                           form=form or {}, error=error), status


def read_quantities(form):
    """Return a list of (MenuItem, quantity) pairs from the order form.

    Raises:
        ValueError: if a quantity is not a whole number between 0 and
            MAX_QUANTITY.
    """
    chosen = []
    for item in restaurant.menu.values():
        raw_qty = form.get(f"qty_{item.item_id}", "").strip() or "0"
        try:
            quantity = int(raw_qty)
        except ValueError:
            raise ValueError(f"Quantity for {item.name} must be a whole "
                             f"number.") from None
        if not 0 <= quantity <= MAX_QUANTITY:
            raise ValueError(f"Quantity for {item.name} must be between 0 "
                             f"and {MAX_QUANTITY}.")
        if quantity > 0:
            chosen.append((item, quantity))
    return chosen


@app.route("/")
def index():
    """Show the menu and the order form."""
    return render_menu()


@app.route("/order", methods=["POST"])
def place_order():
    """Validate the form, build the order and show its bill."""
    form = request.form
    name = form.get("name", "").strip()
    phone = form.get("phone", "").strip()

    # Validate everything before creating an order, so that a mistake
    # does not use up an order number.
    if not name:
        return render_menu(form, "Please enter the customer's name.", 400)
    if sum(ch.isdigit() for ch in phone) < 7:
        return render_menu(form, "Please enter a phone number with at "
                                 "least 7 digits.", 400)
    try:
        chosen = read_quantities(form)
    except ValueError as error:
        return render_menu(form, str(error), 400)
    if not chosen:
        return render_menu(form, "Please add at least one dish to the "
                                 "order.", 400)

    customer = restaurant.find_or_create_customer(name, phone)
    order = Order(restaurant.new_order_id(), customer)
    try:
        for item, quantity in chosen:
            order.add_item(item, quantity)
    except ValueError as error:  # e.g. the item was marked sold out
        return render_menu(form, str(error), 400)

    bill = Bill(order, TAX_RATE)
    bill.calculate_total()
    order.update_status("Paid")
    saved = True
    try:
        bill.save_to_file(BILLS_PATH)
    except OSError as error:
        app.logger.warning("Could not save bill: %s", error)
        saved = False
    return render_template("bill.html", bill=bill, order=order,
                           counts=order.get_item_counts(), saved=saved)


@app.route("/bills")
def bills():
    """List saved bills with a short sales summary."""
    rows = []
    try:
        with open(BILLS_PATH, newline="", encoding="utf-8") as file:
            rows = list(csv.DictReader(file))
    except FileNotFoundError:
        pass  # No bills have been saved yet.
    revenue = sum(float(row["total"]) for row in rows)
    average = revenue / len(rows) if rows else 0.0
    return render_template("bills.html", rows=list(reversed(rows)),
                           revenue=revenue, average=average)


if __name__ == "__main__":
    app.run(debug=True)
