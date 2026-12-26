from typing import Final
from simplibs.regex import Literal


COLON: Final = Literal(":")
"""Regex expression matching the colon character.

Init Params:
    (no parameters)

Pattern:
    Matches exactly one colon character (`:`), taken literally.
    Equivalent regex: `:`

Example:
    COLON
    # Matches: ":"
    # Does not match: "a", "::"
"""

