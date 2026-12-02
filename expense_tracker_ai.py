"""Log expenses from a short note."""
from __future__ import annotations

class Ledger:
    def __init__(self) -> None:
        self.rows: list[dict] = []
    def add(self, note: str) -> dict:
        parts = note.strip().split()
        if len(parts) != 2:
            raise ValueError("use: category amount")
        category, raw = parts
        amount = float(raw)
        if amount <= 0:
            raise ValueError("amount must be positive")
        row = {"category": category.lower(), "amount": amount}
        self.rows.append(row)
        return row
    def total(self, category: str) -> float:
        name = category.strip().lower()
        return sum(row["amount"] for row in self.rows if row["category"] == name)

def main() -> None:
    book = Ledger()
    book.add("food 12.50")
    print(book.total("food"))

if __name__ == "__main__":
    main()
