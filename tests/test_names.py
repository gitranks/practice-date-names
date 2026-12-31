import json
import unittest
from datetime import date
from pathlib import Path

import date_names.names as names
from date_names import languages, long_date, month_name, parse_month, weekday_name


class NamesTest(unittest.TestCase):
    def test_answers_the_names_by_number(self):
        self.assertEqual(month_name(3), "March")
        self.assertEqual(month_name(3, "de"), "März")
        self.assertEqual(weekday_name(7), "Sunday")
        self.assertEqual(weekday_name(1, "de"), "Montag")

    def test_refuses_a_number_that_is_none(self):
        for wrong in (0, 13):
            with self.assertRaisesRegex(ValueError, f"there is no month {wrong}"):
                month_name(wrong)
        with self.assertRaisesRegex(ValueError, "there is no weekday 8"):
            weekday_name(8)

    def test_unknown_language_lists_available_languages(self):
        expected = f"there are no names in 'xx', only in: {', '.join(languages())}"
        for function, argument in (
            (month_name, 1),
            (weekday_name, 1),
            (parse_month, "January"),
            (long_date, date(2026, 1, 1)),
        ):
            with self.subTest(function=function.__name__):
                with self.assertRaises(ValueError) as error:
                    function(argument, "xx")
                self.assertEqual(str(error.exception), expected)

    def test_every_language_is_whole(self):
        self.assertIn("en", languages())
        for language in languages():
            with self.subTest(language=language):
                self.assertEqual(len(set(names.NAMES[language]["months"])), 12)
                self.assertEqual(len(set(names.NAMES[language]["weekdays"])), 7)

    def test_the_file_has_one_name_a_line_and_the_languages_in_order(self):
        text = (Path(names.__file__).parent / "names.json").read_text(encoding="utf-8")
        in_order = dict(sorted(names.NAMES.items()))
        self.assertEqual(text, json.dumps(in_order, ensure_ascii=False, indent=2) + "\n")


class ParseMonthTest(unittest.TestCase):
    def test_reads_a_whole_name_and_a_short_one(self):
        self.assertEqual(parse_month("September"), 9)
        self.assertEqual(parse_month(" Sep "), 9)
        self.assertEqual(parse_month("Okt", "de"), 10)

    def test_refuses_what_is_no_month_and_what_could_be_two(self):
        for text in ("", "Ju", "Mars", "Maybe"):
            with self.subTest(text=text), self.assertRaisesRegex(ValueError, "is no month"):
                parse_month(text)


if __name__ == "__main__":
    unittest.main()
