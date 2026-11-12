"""Pins what order_total returns. A refactoring that changes a value fails the pipeline."""

from candy.pricing import order_total


def test_member_order_with_a_bundle():
    assert order_total([("CHOC", 3), ("GUM", 4)], member = True) == 10.32


def test_non_member_order_without_a_bundle():
    assert order_total([("LOLLY",2), ("FUDGE",1)], member=False) == 6.13


def test_seven_of_one_item_pays_for_five():
    assert order_total([("GUM", 7)], member=True) == 6.00
