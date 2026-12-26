from typing import Final
from simplibs.regex import Literal


PERCENT: Final = Literal("%")
"""Regex expression matching the percent sign character.

Init Params:
    (no parameters)

Pattern:
    Matches exactly one percent sign character (`%`), taken literally.
    Equivalent regex: `%`

Example:
    PERCENT
    # Matches: "%"
    # Does not match: "a", "%%"
"""

