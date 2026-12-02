import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import expense_tracker_ai as m
class T(unittest.TestCase):
    def test_total(self):
        book = m.Ledger()
        book.add("food 12.50")
        book.add("food 2.50")
        self.assertEqual(book.total("food"), 15)
    def test_unknown_category(self):
        self.assertEqual(m.Ledger().total("food"), 0)
    def test_bad_note(self):
        with self.assertRaises(ValueError):
            m.Ledger().add("food")
