from typing import Final
from simplibs.regex import Literal


CARET: Final = Literal("^")
"""Regex expression matching the caret character.

Init Params:
    (no parameters)

Pattern:
    Matches exactly one caret character (`^`), taken literally.
    Equivalent regex: `\\^`

Example:
    CARET
    # Matches: "^"
    # Does not match: "a", "^^"
"""

