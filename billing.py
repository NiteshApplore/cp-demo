def calculate_subtotal(items):
    total = 0
    for item in items:
        total += item["price"] * item["qty"]
    return total


def calculate_tax(amount):
    return amount * 0.05
