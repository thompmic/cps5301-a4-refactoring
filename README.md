# CPS-5301 Assignment 4: Refactoring as a team

Kean University, CPS-5301 Advanced Software Engineering, Fall 2026.

## What this assignment was

A team of five refactored the Keanu's Candy counter program: **we changed the
structure of the code without changing what it does.** The program worked, but
it had common code smells: one-letter variable names, unexplained numbers, a
block of code copied five times, a function in the wrong module, and a function
that did four jobs at once. Each smell was a GitLab issue (#2 to #7).

## Why it was done this way

- **Tests first, so we couldn't change behavior by accident.** Before touching
  a function, we pinned its current output in a test. After every small step
  we ran `pytest`, and if a test failed, we undid the step and made a smaller
  one.
- **One refactoring step per commit**, so each change is easy to review and
  easy to undo.
- **A CI pipeline on every push** runs `ruff format --check .` and `pytest`.
  A merge request could only merge with a green pipeline, a teammate's
  approval and every review thread resolved.
- **Planning the order of the tickets** (issue #1) was part of the
  assignment. `main` started with a failing pipeline, and two tickets changed
  the same function, so the wrong order would have caused failures and merge
  conflicts.

## My part

- Proposed the team plan: the ticket order, the owners, and one reason per
  position.
- **#2 Format the code base:** one commit that runs `ruff format .`, which
  made the pipeline pass so everyone else's branches could pass too.
- **#3 Rename the variables in `order_total`:** turned names like `t`, `s`,
  `p` and `q` into `total`, `line_total`, `price` and `paid_quantity`, one
  rename per commit, with `pytest` passing after each. A reviewer suggested
  renaming `price` to `unit_price`, which I added as a follow-up commit.
- **Reviewed two teammates' merge requests** with line comments: the magic
  numbers ticket (#4) and the move of `name_of` to `catalog` (#6). On #6 I
  requested changes until a duplicate function and duplicate imports were
  removed.

## Result

All seven issues closed, every merge request merged, both pipeline jobs green
on `main`, and the receipts and sales report print exactly what they printed
before. The receipt totals stayed at $10.32 and $6.13 the whole way through.

The issues, merge requests and reviews lived on the course's GitLab. This repo
is a copy of the final `main`.

---

## Original course README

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
