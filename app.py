"""Optional web interface for the Restaurant Management System.

It reuses the same classes as the terminal program (main.py).

Run locally:   python app.py   then open http://127.0.0.1:5000
Deploy:        vercel deploy   (Vercel finds the Flask "app" object here)
"""

import csv
import os

from flask import Flask, redirect, render_template, request, url_for

from bill import Bill
from order import Order
from restaurant import Restaurant

TAX_RATE = 0.07
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Vercel's file system is read-only apart from /tmp, and /tmp is wiped
# whenever the server restarts, so saved bills there are only temporary.
if os.environ.get("VERCEL"):
    BILLS_PATH = "/tmp/bills.csv"
else:
    BILLS_PATH = os.path.join(BASE_DIR, "data", "bills.csv")

app = Flask(__name__)
restaurant = Restaurant("Gisma Bistro", os.path.join(BASE_DIR, "data"))
restaurant.load_data()


@app.route("/")
def index():
    """Show the menu with a quantity box for each available item."""
    return render_template("index.html", restaurant=restaurant,
                           menu=restaurant.get_menu_by_category(),
                           error=request.args.get("error"))


@app.route("/order", methods=["POST"])
def place_order():
    """Build an order from the submitted form and show its bill."""
    name = request.form.get("name", "").strip()
    phone = request.form.get("phone", "").strip()
    if not name or not phone:
        return redirect(url_for("index", error="Name and phone are required."))

    customer = restaurant.find_or_create_customer(name, phone)
    order = Order(restaurant.new_order_id(), customer)
    for item in restaurant.menu.values():
        raw_qty = request.form.get(f"qty_{item.item_id}", "0").strip() or "0"
        try:
            quantity = int(raw_qty)
            if quantity > 0:
                order.add_item(item, quantity)
        except ValueError:
            return redirect(url_for(
                "index", error=f"Invalid quantity for {item.name}."))

    if not order.items:
        return redirect(url_for("index", error="Please choose at least "
                                               "one item."))

    bill = Bill(order, TAX_RATE)
    bill.calculate_total()
    order.update_status("Paid")
    try:
        bill.save_to_file(BILLS_PATH)
    except OSError as error:
        app.logger.warning("Could not save bill: %s", error)
    return render_template("bill.html", bill=bill, order=order,
                           counts=order.get_item_counts())


@app.route("/bills")
def bills():
    """List the bills saved so far."""
    rows = []
    if os.path.exists(BILLS_PATH):
        with open(BILLS_PATH, newline="", encoding="utf-8") as file:
            rows = list(csv.DictReader(file))
    return render_template("bills.html", rows=reversed(rows))


if __name__ == "__main__":
    app.run(debug=True)
