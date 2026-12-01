"""Pin receipt_text output before refactoring it (#5)."""

from candy.receipt import receipt_text

# member order with a bundle (3 x CHOC)
MEMBER_ORDER = [("CHOC", 3), ("GUM", 1)]
# non-member order, no bundle (all quantities under 3)
NONMEMBER_ORDER = [("GUM", 2), ("LOLLY", 1)]

EXPECTED_MEMBER = [
    "Keanu's Candy",
    "----------------------------------",
    "Chocolate bar    3 x  3.50   10.50",
    "Gum pack         1 x  1.25    1.25",
    "----------------------------------",
    "Subtotal                     11.75",
    "Bundle deal                  -3.50",
    "Member discount              -0.83",
    "Tax                           0.49",
    "Total                         7.92",
]

EXPECTED_NONMEMBER = [
    "Keanu's Candy",
    "----------------------------------",
    "Gum pack         2 x  1.25    2.50",
    "Lollipop         1 x  0.75    0.75",
    "----------------------------------",
    "Subtotal                      3.25",
    "Tax                           0.22",
    "Total                         3.47",
]


def test_member_receipt_with_bundle():
    actual = receipt_text(MEMBER_ORDER, True)
    assert actual.split("\n") == EXPECTED_MEMBER


def test_nonmember_receipt_without_bundle():
    actual = receipt_text(NONMEMBER_ORDER, False)
    assert actual.split("\n") == EXPECTED_NONMEMBER
