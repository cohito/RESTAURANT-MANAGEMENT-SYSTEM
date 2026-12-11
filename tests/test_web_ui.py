"""End-to-end browser tests for the Jikoni Afrika web interface.

Each test opens the site in a real browser (via Playwright), acts like a
customer or member of staff, and checks what appears on screen.

Run with:  pytest            (see README for browser set-up)
"""

import re

from playwright.sync_api import Page, expect


def add(page: Page, dish: str, times: int = 1):
    """Click the + button of a dish the given number of times."""
    for _ in range(times):
        page.get_by_role("button", name=f"Add one {dish}").click()


def fill_customer(page: Page, name="Wanjiru Kamau", phone="0700 111 222"):
    """Fill in the customer details in the order panel."""
    page.get_by_label("Full name").fill(name)
    page.get_by_label("Phone number").fill(phone)


# ---------- Menu page ----------

def test_menu_shows_african_dishes_by_category(page: Page, shot):
    """The menu lists every section and dishes from across Africa."""
    page.goto("/")
    expect(page).to_have_title(re.compile("Jikoni Afrika"))
    expect(page.get_by_role("heading", name="Flavours from across Africa")
           ).to_be_visible()
    for section in ["Starters", "Mains", "Desserts", "Drinks"]:
        expect(page.get_by_role("heading", name=section, exact=True)
               ).to_be_visible()
    for dish in ["Nyama Choma", "Jollof Rice & Chicken",
                 "Doro Wat with Injera", "Kenyan Chai"]:
        expect(page.locator(".dish", has_text=dish)).to_be_visible()
    shot("01-menu")


def test_dietary_tags_are_shown(page: Page):
    """Dishes show labels such as Vegan and Spicy."""
    page.goto("/")
    misir = page.locator(".dish", has_text="Misir Wat")
    for tag in ["Vegan", "Spicy", "Gluten-free"]:
        expect(misir.get_by_text(tag, exact=True)).to_be_visible()


def test_sold_out_dish_cannot_be_ordered(page: Page):
    """A sold-out dish shows a label and has no quantity control."""
    page.goto("/")
    bobotie = page.locator(".dish", has_text="Bobotie")
    expect(bobotie.get_by_text("Sold out today")).to_be_visible()
    expect(bobotie.get_by_role("button")).to_have_count(0)


# ---------- Live order summary ----------

def test_place_order_disabled_until_a_dish_is_chosen(page: Page):
    """The order button only becomes active once something is added."""
    page.goto("/")
    button = page.locator("#submit-btn")
    expect(button).to_be_disabled()
    expect(page.get_by_text("Your order is empty")).to_be_visible()
    add(page, "Kenyan Chai")
    expect(button).to_be_enabled()
    expect(page.get_by_text("Your order is empty")).to_be_hidden()


def test_summary_updates_totals_live(page: Page, shot):
    """Adding dishes updates the subtotal, 7% tax and total instantly."""
    page.goto("/")
    add(page, "Jollof Rice & Chicken", 2)   # 2 x 14.00 = 28.00
    add(page, "Kenyan Chai")                # 1 x  3.00 =  3.00
    summary = page.locator("#summary-items")
    expect(summary).to_contain_text("Jollof Rice & Chicken")
    expect(summary).to_contain_text("Kenyan Chai")
    expect(page.locator("#t-subtotal")).to_have_text("€31.00")
    expect(page.locator("#t-tax")).to_have_text("€2.17")
    expect(page.locator("#t-total")).to_have_text("€33.17")
    expect(page.locator("#submit-btn")).to_have_text(
        "Place order · €33.17")
    expect(page.locator(".dish", has_text="Jollof Rice & Chicken")
           ).to_have_class(re.compile("is-selected"))
    shot("02-live-summary")


def test_minus_button_never_goes_below_zero(page: Page):
    """Pressing − more times than + leaves the quantity at 0."""
    page.goto("/")
    add(page, "Akara")
    minus = page.get_by_role("button", name="Remove one Akara")
    minus.click()
    minus.click()
    expect(page.get_by_label("Quantity of Akara")).to_have_value("0")
    expect(page.locator("#t-total")).to_have_text("€0.00")


# ---------- Placing an order ----------

def test_complete_order_shows_itemised_receipt(page: Page, shot):
    """A valid order produces a paid, itemised bill with correct totals."""
    page.goto("/")
    add(page, "Samosa (3 pcs)")              # 5.50
    add(page, "Nyama Choma", 2)              # 33.00
    add(page, "Hibiscus Iced Tea (Zobo)", 2)  # 7.00
    fill_customer(page)
    page.locator("#submit-btn").click()

    expect(page.get_by_text(re.compile(r"Order #\d+ placed"))).to_be_visible()
    receipt = page.locator(".receipt")
    expect(receipt).to_contain_text("Wanjiru Kamau")
    expect(receipt).to_contain_text("Paid")
    expect(receipt.locator("tbody tr")).to_have_count(3)
    expect(receipt).to_contain_text("€45.50")   # subtotal
    expect(receipt).to_contain_text("€3.19")    # 7% tax
    expect(receipt.locator("tr.grand")).to_contain_text("€48.69")
    shot("03-receipt")


def test_short_phone_number_is_rejected_and_input_kept(page: Page, shot):
    """Invalid details show an error without losing the customer's order."""
    page.goto("/")
    add(page, "Suya Skewers", 3)
    fill_customer(page, phone="12")
    page.locator("#submit-btn").click()

    expect(page.get_by_role("alert")).to_contain_text("at least 7 digits")
    expect(page.get_by_label("Full name")).to_have_value("Wanjiru Kamau")
    expect(page.get_by_label("Quantity of Suya Skewers")).to_have_value("3")
    expect(page.locator("#t-subtotal")).to_have_text("€22.50")
    shot("04-validation-error")


def test_typed_quantity_is_capped_in_the_browser(page: Page):
    """Typing more than 20 portions is reduced to 20 as soon as you leave
    the box."""
    page.goto("/")
    box = page.get_by_label("Quantity of Akara")
    box.fill("50")
    box.blur()
    expect(box).to_have_value("20")


def test_server_rejects_quantity_above_limit(page: Page):
    """Even if the browser check is bypassed, the server refuses more than
    20 portions of one dish."""
    page.goto("/")
    add(page, "Akara")
    fill_customer(page)
    # Simulate a tampered request: change the value without browser events
    # and switch off the browser's own max="20" validation.
    page.get_by_label("Quantity of Akara").evaluate("el => el.value = '50'")
    page.locator("#order-form").evaluate("form => form.noValidate = true")
    page.locator("#submit-btn").click()
    expect(page.get_by_role("alert")).to_contain_text("between 0 and 20")


# ---------- Sales page ----------

def test_sales_page_starts_empty(page: Page):
    """With no orders yet, the sales page shows a helpful empty state."""
    page.goto("/bills")
    expect(page.get_by_role("heading", name="No sales yet")).to_be_visible()
    expect(page.locator(".stat", has_text="Orders")).to_contain_text("0")


def test_sales_page_records_orders_and_revenue(page: Page, shot):
    """Paid orders appear in the sales table and update the totals."""
    for name, dish in [("Amina Yusuf", "Swahili Pilau"),
                       ("Kofi Mensah", "Egusi & Pounded Yam")]:
        page.goto("/")
        add(page, dish)
        fill_customer(page, name=name, phone=f"07{len(name):08d}")
        page.locator("#submit-btn").click()
        expect(page.locator(".receipt")).to_be_visible()

    page.get_by_role("link", name="Sales").click()
    rows = page.locator(".data-table tbody tr")
    expect(rows).to_have_count(2)
    expect(rows.first).to_contain_text("Kofi Mensah")   # newest first
    # 13.00 + 15.00 = 28.00 subtotal, plus 7% tax on each bill.
    expect(page.locator(".stat", has_text="Revenue")
           ).to_contain_text("€29.96")
    shot("05-sales")


# ---------- Mobile ----------

def test_mobile_layout_shows_order_bar(page: Page, shot):
    """On a phone, a bottom bar shows the order total once items are added."""
    page.set_viewport_size({"width": 390, "height": 844})
    page.goto("/")
    bar = page.locator("#mobile-bar")
    expect(bar).not_to_have_class(re.compile("is-visible"))
    add(page, "Mandazi (4 pcs)", 2)
    expect(bar).to_have_class(re.compile("is-visible"))
    expect(bar).to_contain_text("2 items")
    expect(bar).to_contain_text("€9.63")    # 9.00 + 0.63 tax
    page.screenshot(path="tests/screenshots/06-mobile.png")
