"""What an order costs at the counter."""

from candy.catalog import CATALOG


def order_total(order, member):
    """Total in dollars for an order, a list of (code, quantity) pairs."""
    total = 0
    for code, quantity in order:
        price = CATALOG[code][1]
        q = quantity
        q = q - q // 3
        line_total = price * q
        if member:
            line_total = line_total * 0.9
        total = total + line_total
    total = total + total * 0.06625
    return round(total, 2)
