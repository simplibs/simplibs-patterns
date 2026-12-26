from typing import Final
from simplibs.regex import Literal


EQUALS: Final = Literal("=")
"""Regex expression matching the equals sign character.

Init Params:
    (no parameters)

Pattern:
    Matches exactly one equals sign character (`=`), taken literally.
    Equivalent regex: `=`

Example:
    EQUALS
    # Matches: "="
    # Does not match: "a", "=="
"""

