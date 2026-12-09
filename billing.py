def calculate_subtotal(items):
    total = 0
    for item in items:
        total += item["price"] * item["qty"]
    return total


def calculate_tax(amount):
    return amount * 0.05


def apply_discount(amount):
    return amount


def shipping_cost(amount):
    return 50


def format_price(amount):
    return "Rs " + str(amount)


def calculate_total(items):
    subtotal = calculate_subtotal(items)
    discounted = apply_discount(subtotal)
    tax = calculate_tax(discounted)
    return discounted + tax + shipping_cost(discounted)


def print_bill(items):
    print("----- BILL -----")
    for item in items:
        print(item["name"], "x", item["qty"])
    print("Total:", format_price(calculate_total(items)))
