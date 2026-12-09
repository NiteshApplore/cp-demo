def calculate_subtotal(items):
    total = 0
    for item in items:
        if item["qty"] <= 0:
            continue
        total += item["price"] * item["qty"]
    return total


def calculate_tax(amount):
    return amount * 0.18


def apply_discount(amount):
    if amount > 200:
        return amount * 0.9
    return amount


def shipping_cost(amount):
    if amount > 300:
        return 0
    return 50


def format_price(amount):
    return "Rs " + format(amount, ",.2f")


def calculate_total(items):
    subtotal = calculate_subtotal(items)
    discounted = apply_discount(subtotal)
    tax = calculate_tax(discounted)
    return discounted + tax + shipping_cost(discounted)


def print_bill(items):
    print("===== MY SHOP BILL =====")
    for item in items:
        print(item["name"], "x", item["qty"])
    print("Total:", format_price(calculate_total(items)))


cart = [
    {"name": "Pen", "price": 10, "qty": 5},
    {"name": "Notebook", "price": 60, "qty": 3},
]
print_bill(cart)
