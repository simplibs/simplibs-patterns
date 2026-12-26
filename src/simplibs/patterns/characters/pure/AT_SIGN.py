from typing import Final
from simplibs.regex import Literal


AT_SIGN: Final = Literal("@")
"""Regex expression matching the at sign character.

Init Params:
    (no parameters)

Pattern:
    Matches exactly one at sign character (`@`), taken literally.
    Equivalent regex: `@`

Example:
    AT_SIGN
    # Matches: "@"
    # Does not match: "a", "@@"
"""

