"""The receipt handed to the customer."""

from candy.catalog import CATALOG, name_of
from candy.pricing import order_total

WIDTH = 34


def item_line(code, qty):
    """One receipt row for an item: name, quantity, unit price, line amount."""
    price = CATALOG[code][1]
    return (
        name_of(code).ljust(15)
        + str(qty).rjust(3)
        + " x "
        + format(price, ".2f").rjust(5)
        + format(price * qty, ".2f").rjust(8)
    )


def money_row(label, amount):
    text = format(amount, ".2f")
    return label + " " * (WIDTH - len(label) - len(text)) + text


def receipt_text(order, member):
    """The receipt for an order as one string, one row per line."""
    lines = []
    lines.append("Keanu's Candy")
    lines.append("-" * WIDTH)
    subtotal = 0
    bundle = 0
    for code, qty in order:
        lines.append(item_line(code, qty))
        subtotal = subtotal + CATALOG[code][1] * qty
        bundle = bundle + CATALOG[code][1] * (qty // 3)
    lines.append("-" * WIDTH)
    lines.append(money_row("Subtotal", subtotal))
    if bundle:
        lines.append(money_row("Bundle deal", -bundle))
    discount = 0
    if member:
        discount = (subtotal - bundle) * 0.1
        lines.append(money_row("Member discount", -discount))
    tax = (subtotal - bundle - discount) * 0.06625
    lines.append(money_row("Tax", tax))
    total = order_total(order, member)
    lines.append(money_row("Total", total))
    return "\n".join(lines)
