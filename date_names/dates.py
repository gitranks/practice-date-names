"""Small sums with dates, and dates written out as people say them."""

from datetime import date, timedelta

from date_names.names import month_name, weekday_name


def week_start(day: date, first: str = "monday") -> date:
    """The first day of the week that `day` is in. `first` is the day a week starts on, `monday` or `sunday`."""
    if first not in ("monday", "sunday"):
        raise ValueError(f"a week starts on monday or sunday, not on {first}")
    return day - timedelta(days=day.weekday())


def week_number(day: date) -> str:
    """The week as ISO 8601 writes it, such as `2026-W05`. Its year can differ from the date's around New Year."""
    year, week, _ = day.isocalendar()
    return f"{year}-W{week:02}"


def days_between(start: date, end: date) -> int:
    """How many days from `start` to `end`; below 0 when `end` is earlier."""
    return (end - start).days


def ordinal(number: int) -> str:
    """The number as English counts days: 1st, 2nd, 3rd, 4th, and 11th, 12th, 13th."""
    if number % 100 in (11, 12, 13):
        return f"{number}th"
    ending = {1: "st", 2: "nd", 3: "rd"}.get(number % 10, "th")
    return f"{number}{ending}"


def long_date(day: date, language: str = "en") -> str:
    """The date written out: `Friday, May 1st, 2026`, or `Freitag, 1. Mai 2026` in every other language."""
    weekday = weekday_name(day.isoweekday(), language)
    month = month_name(day.month, language)
    if language == "en":
        return f"{weekday}, {month} {ordinal(day.day)}, {day.year}"
    return f"{weekday}, {day.day}. {month} {day.year}"
