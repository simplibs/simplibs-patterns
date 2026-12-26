from typing import Final
from simplibs.regex import Literal


PIPE: Final = Literal("|")
"""Regex expression matching the pipe character.

Init Params:
    (no parameters)

Pattern:
    Matches exactly one pipe character (`|`), taken literally.
    Equivalent regex: `\\|`

Example:
    PIPE
    # Matches: "|"
    # Does not match: "a", "||"
"""

