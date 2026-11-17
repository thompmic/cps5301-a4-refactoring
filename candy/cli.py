"""Command line for the counter."""

import sys

from candy.receipt import receipt_text
from candy.report import daily_report

USAGE = """\
Usage:
    python -m candy receipt CHOC=3 GUM=4 member
    python -m candy report data/sales.txt report.txt
"""


def parse_order(words):
    """Turn ["CHOC=3", "GUM=4", "member"] into ([("CHOC", 3), ("GUM", 4)], True)."""
    order = []
    member = False
    for word in words:
        if word == "member":
            member = True
        else:
            code, qty = word.split("=")
            order.append((code, int(qty)))
    return order, member


def read_sales(path):
    """One order per line of the file, in the same words as the command line."""
    sales = []
    with open(path) as f:
        for line in f:
            if line.strip():
                sales.append(parse_order(line.split()))
    return sales


def main(args=None):
    if args is None:
        args = sys.argv[1:]
    if not args:
        print(USAGE)
        return
    if args[0] == "receipt":
        order, member = parse_order(args[1:])
        print(receipt_text(order, member))
    elif args[0] == "report":
        print(daily_report(read_sales(args[1]), args[2]))
    else:
        print(USAGE)
