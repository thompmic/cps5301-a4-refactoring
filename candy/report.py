"""The end-of-day sales report."""

from candy.pricing import order_total
from candy.catalog import name_of


def sales_total(sales):
    """The day's takings: the sum of every receipt's total."""
    total = 0
    for order, member in sales:
        total = total + order_total(order, member)
    return total


def units_sold(sales):
    """Units sold of each item code over the day, as {code: units}."""
    counts = {}
    for order, member in sales:
        for code, qty in order:
            counts[code] = counts.get(code, 0) + qty
    return counts


def report_text(receipts, total, counts):
    """Lay out the report: receipt count, sales total and the best seller."""
    best = max(counts, key=counts.get)
    lines = ["Daily report"]
    lines.append("Receipts: " + str(receipts))
    lines.append("Sales: $" + format(total, ".2f"))
    lines.append("Best seller: " + name_of(best) + " (" + str(counts[best]) + " sold)")
    return "\n".join(lines)


def write_report(path, text):
    """Save the report text to path, ending with a newline."""
    with open(path, "w") as f:
        f.write(text + "\n")


def daily_report(sales, path):
    """Write the day's report to path and return its text.

    sales: list of (order, member) pairs, one per receipt of the day.
    """
    total = sales_total(sales)
    counts = units_sold(sales)
    text = report_text(len(sales), total, counts)
    write_report(path, text)
    return text
