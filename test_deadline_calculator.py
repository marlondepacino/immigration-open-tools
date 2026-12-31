import unittest
from datetime import date, timedelta
from deadline_calculator import days_remaining


class TestDeadlineCalculator(unittest.TestCase):

    def test_future_deadline(self):
        deadline = date.today() + timedelta(days=30)
        self.assertEqual(
            days_remaining(deadline.isoformat()), 30
        )

    def test_today_deadline(self):
        self.assertEqual(
            days_remaining(date.today().isoformat()), 0
        )

    def test_past_deadline(self):
        deadline = date.today() - timedelta(days=10)
        self.assertEqual(
            days_remaining(deadline.isoformat()), -10
        )

    def test_invalid_date(self):
        with self.assertRaises(ValueError):
            days_remaining("invalid-date")

    def test_nonexistent_date(self):
        with self.assertRaises(ValueError):
            days_remaining("2026-02-30")


if __name__ == "__main__":
    unittest.main()
