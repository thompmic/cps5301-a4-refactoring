"""The receipt handed to the customer."""

from candy.catalog import CATALOG
from candy.pricing import order_total
from candy.catalog import CATALOG, name_of

WIDTH = 34


def name_of(code):
    """Display name of an item code."""
    return CATALOG[code][0]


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
    lines.append(
        "Subtotal"
        + " " * (WIDTH - len("Subtotal") - len(format(subtotal, ".2f")))
        + format(subtotal, ".2f")
    )
    if bundle:
        lines.append(
            "Bundle deal"
            + " " * (WIDTH - len("Bundle deal") - len(format(-bundle, ".2f")))
            + format(-bundle, ".2f")
        )
    discount = 0
    if member:
        discount = (subtotal - bundle) * 0.1
        lines.append(
            "Member discount"
            + " " * (WIDTH - len("Member discount") - len(format(-discount, ".2f")))
            + format(-discount, ".2f")
        )
    tax = (subtotal - bundle - discount) * 0.06625
    lines.append(
        "Tax"
        + " " * (WIDTH - len("Tax") - len(format(tax, ".2f")))
        + format(tax, ".2f")
    )
    total = order_total(order, member)
    lines.append(
        "Total"
        + " " * (WIDTH - len("Total") - len(format(total, ".2f")))
        + format(total, ".2f")
    )
    return "\n".join(lines)
