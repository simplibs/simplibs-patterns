from typing import Final
from simplibs.regex import Literal


SINGLE_QUOTE: Final = Literal("'")
"""Regex expression matching the single quote character.

Init Params:
    (no parameters)

Pattern:
    Matches exactly one single quote character (`'`), taken literally.
    Equivalent regex: `'`

Example:
    SINGLE_QUOTE
    # Matches: "'"
    # Does not match: "a", "''"
"""

