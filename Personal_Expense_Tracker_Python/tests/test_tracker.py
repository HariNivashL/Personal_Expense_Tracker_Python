"""Basic tests for the expense tracker."""
import unittest
from unittest.mock import patch
import tracker

class TrackerTests(unittest.TestCase):
    @patch("tracker.load_data")
    @patch("tracker.save_data")
    def test_add_expense(self, save_mock, load_mock):
        load_mock.return_value = {
            "users": {}, "expenses": {"tester": []}, "budgets": {}
        }
        item = tracker.add_expense("tester", 100, "Food", "Lunch")
        self.assertEqual(item["amount"], 100.0)
        self.assertEqual(item["category"], "Food")
        save_mock.assert_called_once()

    def test_reject_zero_amount(self):
        with self.assertRaises(ValueError):
            tracker.add_expense("tester", 0, "Food")

if __name__ == "__main__":
    unittest.main()
