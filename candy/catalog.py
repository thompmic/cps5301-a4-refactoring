"""The items Keanu's Candy sells at the counter."""

# code: (display name, unit price in dollars)
CATALOG = {
    "CHOC": ("Chocolate bar", 3.50),
    "GUM": ("Gum pack", 1.25),
    "LOLLY": ("Lollipop", 0.75),
    "FUDGE": ("Fudge square", 4.25),
    "TAFFY": ("Taffy bag", 2.00),
}


def name_of(code):
    """Display name of an item code."""
    return CATALOG[code][0]
