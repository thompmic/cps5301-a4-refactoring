"""Pins the display names returned for catalog item codes."""

from candy.receipt import name_of
from candy.catalog import name_of


def test_name_of_returns_catalog_display_names():
    assert name_of("CHOC") == "Chocolate bar"
    assert name_of("GUM") == "Gum pack"
    assert name_of("LOLLY") == "Lollipop"
