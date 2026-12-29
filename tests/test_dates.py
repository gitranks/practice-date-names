import contextlib
import io
import unittest
from datetime import date

from date_names import days_between, long_date, week_start
from date_names.cli import main


class DatesTest(unittest.TestCase):
    def test_a_week_starts_on_monday(self):
        for day in (date(2026, 4, 27), date(2026, 5, 1), date(2026, 5, 3)):
            self.assertEqual(week_start(day), date(2026, 4, 27))

    def test_refuses_another_first_day(self):
        with self.assertRaisesRegex(ValueError, "not on friday"):
            week_start(date(2026, 5, 1), "friday")

    def test_counts_days_both_ways(self):
        self.assertEqual(days_between(date(2028, 2, 28), date(2028, 3, 1)), 2)
        self.assertEqual(days_between(date(2026, 5, 2), date(2026, 5, 1)), -1)

    def test_writes_a_date_out(self):
        self.assertEqual(long_date(date(2026, 5, 1)), "Friday, May 1st, 2026")
        self.assertEqual(long_date(date(2026, 5, 22)), "Friday, May 22nd, 2026")
        self.assertEqual(long_date(date(2026, 5, 1), "de"), "Freitag, 1. Mai 2026")

    def test_days_11_to_13_end_in_th(self):
        self.assertEqual(long_date(date(2026, 5, 11)), "Monday, May 11th, 2026")
        self.assertEqual(long_date(date(2026, 5, 12)), "Tuesday, May 12th, 2026")
        self.assertEqual(long_date(date(2026, 5, 13)), "Wednesday, May 13th, 2026")
        self.assertEqual(long_date(date(2026, 5, 23)), "Saturday, May 23rd, 2026")
        self.assertEqual(long_date(date(2026, 5, 31)), "Sunday, May 31st, 2026")


class CliTest(unittest.TestCase):
    def test_prints_the_date_and_its_week(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = main(["2026-05-01", "--language", "de"])
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue(), "Freitag, 1. Mai 2026\n2026-W18, from Montag, 27. April 2026\n")


if __name__ == "__main__":
    unittest.main()
