"""Pins what daily_report returns and writes. A refactoring that changes either fails."""

from candy.report import daily_report

# three receipts of one day; their totals are pinned in test_pricing.py
SALES = [
    ([("CHOC", 3), ("GUM", 4)], True),  # 10.32
    ([("LOLLY", 2), ("FUDGE", 1)], False),  # 6.13
    ([("GUM", 7)], True),  # 6.00
]

EXPECTED_TEXT = "\n".join(
    [
        "Daily report",
        "Receipts: 3",
        "Sales: $22.45",
        "Best seller: Gum pack (11 sold)",
    ]
)


def test_daily_report_returns_the_report_text(tmp_path):
    assert daily_report(SALES, tmp_path / "report.txt") == EXPECTED_TEXT


def test_daily_report_writes_the_report_to_the_file(tmp_path):
    path = tmp_path / "report.txt"
    daily_report(SALES, path)
    assert path.read_text() == EXPECTED_TEXT + "\n"
