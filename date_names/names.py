"""The names of months and weekdays. They are in `names.json`, one name a line, with the languages in order."""

import json
from pathlib import Path
from typing import Dict, List

NAMES: Dict[str, Dict[str, List[str]]] = json.loads(
    (Path(__file__).parent / "names.json").read_text(encoding="utf-8")
)


def languages() -> List[str]:
    """The codes of the languages there are names in, such as `en`."""
    return list(NAMES)


def _names_of(language: str) -> Dict[str, List[str]]:
    if language not in NAMES:
        known = ", ".join(languages())
        raise ValueError(f"there are no names in {language!r}, only in: {known}")
    return NAMES[language]


def month_name(month: int, language: str = "en") -> str:
    """The name of a month, 1 for January to 12 for December."""
    if not 1 <= month <= 12:
        raise ValueError(f"there is no month {month}")
    return _names_of(language)["months"][month - 1]


def weekday_name(weekday: int, language: str = "en") -> str:
    """The name of a weekday, 1 for Monday to 7 for Sunday, as ISO 8601 counts them."""
    if not 1 <= weekday <= 7:
        raise ValueError(f"there is no weekday {weekday}")
    return _names_of(language)["weekdays"][weekday - 1]


def parse_month(text: str, language: str = "en") -> int:
    """The number of a month from its name, or from the first three letters or more of it."""
    months = _names_of(language)["months"]
    start = text.strip()
    if len(start) >= 3:
        for number, name in enumerate(months, start=1):
            if name.startswith(start):
                return number
    raise ValueError(f"{text!r} is no month")
