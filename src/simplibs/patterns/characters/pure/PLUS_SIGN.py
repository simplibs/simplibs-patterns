from typing import Final
from simplibs.regex import Literal


PLUS_SIGN: Final = Literal("+")
"""Regex expression matching the plus sign character.

Init Params:
    (no parameters)

Pattern:
    Matches exactly one plus sign character (`+`), taken literally.
    Equivalent regex: `\\+`

Example:
    PLUS_SIGN
    # Matches: "+"
    # Does not match: "a", "++"
"""

