from typing import Final
from simplibs.regex import CharacterClass, Literal
# Outers
from ...characters import SPACE
from ...dates import ISO_DATE
# Inners
from .ISO_TIME import ISO_TIME


DATE_TIME: Final = ISO_DATE + CharacterClass(Literal("T"), SPACE) + ISO_TIME
"""Regex expression matching a date and a time together.

Init Params:
    (no parameters)

Pattern:
    An `ISO_DATE`, a `T` or a space, and an `ISO_TIME`.

Example:
    DATE_TIME
    # Matches: "2026-09-30T14:30:05", "2026-09-30 14:30:05.5"
    # Does not match: "2026-09-30", "14:30:05", "2026-09-30T14:30"
"""
