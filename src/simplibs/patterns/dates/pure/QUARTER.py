from typing import Final
from simplibs.regex import CharacterClass, CharacterRange, Literal


QUARTER: Final = Literal("Q") + CharacterClass(CharacterRange("1", "4"))
"""Regex expression matching a calendar quarter.

Init Params:
    (no parameters)

Pattern:
    `Q1`–`Q4`.
    Equivalent regex: `Q[1-4]`

Example:
    QUARTER
    # Matches: "Q1", "Q4"
    # Does not match: "Q0", "Q5", "1"
"""

