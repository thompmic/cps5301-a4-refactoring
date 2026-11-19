"""What an order costs at the counter."""

from candy.catalog import CATALOG


def order_total(order, member):
    """Total in dollars for an order, a list of (code, quantity) pairs."""
    total = 0
    for l in order:
        p = CATALOG[l[0]][1]
        q = l[1]
        q = q - q // 3
        s = p * q
        if member:
            s = s * 0.9
        total = total + s
    total = total + total * 0.06625
    return round(total, 2)
