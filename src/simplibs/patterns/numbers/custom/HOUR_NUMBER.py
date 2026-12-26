from typing import Final
from simplibs.regex import CharacterClass, CharacterRange, Literal
# Outers
from ...characters import DECIMAL_DIGIT


HOUR_NUMBER: Final = CharacterClass(Literal("0"), Literal("1")) + DECIMAL_DIGIT | Literal("2") + CharacterClass(CharacterRange("0", "3"))
"""Regex expression matching a two-digit hour in 24-hour form.

Init Params:
    (no parameters)

Pattern:
    `00`–`23`, always two digits.
    Equivalent regex: `[01][0-9]|2[0-3]`

Example:
    HOUR_NUMBER
    # Matches: "00", "09", "19", "23"
    # Does not match: "24", "7", "123"
"""

