from typing import Final
from simplibs.regex import Literal


ASTERISK: Final = Literal("*")
"""Regex expression matching the asterisk character.

Init Params:
    (no parameters)

Pattern:
    Matches exactly one asterisk character (`*`), taken literally.
    Equivalent regex: `\\*`

Example:
    ASTERISK
    # Matches: "*"
    # Does not match: "a", "**"
"""

