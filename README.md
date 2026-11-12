# Keanu's Candy counter program

Prints a receipt for one order and writes the end-of-day sales report.

```
python -m candy receipt CHOC=3 GUM=4 member
python -m candy report data/sales.txt report.txt
```

Store rules: every third unit of the same item is free; members pay 10% less on the
units they are charged for; New Jersey sales tax (6.625%) is added at the end.

## Files

| File | What it holds |
| --- | --- |
| `candy/catalog.py` | the items and their prices |
| `candy/pricing.py` | `order_total`, the price of an order |
| `candy/receipt.py` | `receipt_text`, the receipt as text |
| `candy/report.py` | `daily_report`, the end-of-day report |
| `candy/cli.py` | the command line |
| `tests/` | pytest tests |
| `data/sales.txt` | one day of orders, one per line |

## Checks

The pipeline in `.gitlab-ci.yml` runs two jobs on every push, and a merge request
cannot be merged until both pass. To run the same checks locally:

```
pip install ruff==0.17.3 pytest==9.2.0
ruff format --check .      # reports files the formatter would change
ruff format .              # formats them
pytest                     # runs every test under tests/
```

Python 3.9 or newer. No other packages.
