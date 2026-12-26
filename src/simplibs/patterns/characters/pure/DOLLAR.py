from typing import Final
from simplibs.regex import Literal


DOLLAR: Final = Literal("$")
"""Regex expression matching the dollar sign character.

Init Params:
    (no parameters)

Pattern:
    Matches exactly one dollar sign character (`$`), taken literally.
    Equivalent regex: `\\$`

Example:
    DOLLAR
    # Matches: "$"
    # Does not match: "a", "$$"
"""

