# AI Expense Tracker

An expense tracker that accepts a short note: category and amount. Totals add up by category.

People look this up as `ai expense tracker github` when they want source code they can run, read, and change.

## Features

- A note is a category and an amount.
- Amounts must be positive.
- total() sums one category.
- An unknown category total is zero.

## Quick start

```bash
python expense_tracker_ai.py
python test_expense_tracker_ai.py
```

## Example

```python
from expense_tracker_ai import Ledger
book = Ledger()
book.add("food 12.50")
print(book.total("food"))
```

## How it fits together

add() parses the note. total() is the number you show for that category.

## Limits

Currency conversion is not included. Amounts are in the unit you type.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
