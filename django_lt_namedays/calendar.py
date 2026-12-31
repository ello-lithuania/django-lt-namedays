"""Lithuanian name days by calendar day."""
import unicodedata
from functools import lru_cache
from pathlib import Path


def _key(name):
    return unicodedata.normalize("NFC", name).casefold()


@lru_cache(maxsize=None)
def _days():
    text = (Path(__file__).parent / "namedays.txt").read_text(encoding="utf-8")
    rows = (line.split() for line in text.splitlines() if line and not line.startswith("#"))
    return {(int(day[:2]), int(day[3:])): tuple(names) for day, *names in rows}


@lru_cache(maxsize=None)
def _by_name():
    result = {}
    for day, names in _days().items():
        for name in names:
            result.setdefault(_key(name), []).append(day)
    return result


def names_on(date):
    """Names that have their day on the date."""
    return _days().get((date.month, date.day), ())


def days_of(name):
    """(month, day) pairs of a name, in calendar order."""
    return tuple(sorted(_by_name().get(_key(name.strip()), ())))


def celebrating(people, date, field="first_name"):
    """The people, for example a user queryset, whose first name has its day on the date."""
    today = {_key(name) for name in names_on(date)}
    return [person for person in people if _key((getattr(person, field) or "").strip().split(" ")[0]) in today]
