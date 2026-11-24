"""What an order costs at the counter."""

from candy.catalog import CATALOG

BUNDLE_SIZE = 3
MEMBER_PRICE_MULTIPLIER = 0.9
SALES_TAX_RATE = 0.06625
CATALOG_PRICE_INDEX = 1


def order_total(order, member):
    """Total in dollars for an order, a list of (code, quantity) pairs."""
    total = 0
    for code, quantity in order:
        unit_price = CATALOG[code][CATALOG_PRICE_INDEX]
        paid_quantity = quantity - quantity // BUNDLE_SIZE
        line_total = unit_price * paid_quantity
        if member:
            line_total = line_total * MEMBER_PRICE_MULTIPLIER
        total = total + line_total
    total = total + total * SALES_TAX_RATE
    return round(total, 2)
