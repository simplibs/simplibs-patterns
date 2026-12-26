from typing import Final
from simplibs.regex import ONE_OR_MORE, WHITESPACE


WHITESPACE_TEXT: Final = ONE_OR_MORE(WHITESPACE)
"""Regex expression matching text made only of whitespace.

Init Params:
    (no parameters)

Pattern:
    One or more whitespace characters.
    Equivalent regex: `\\s+`

Example:
    WHITESPACE_TEXT
    # Matches: " ", "\\t\\n "
    # Does not match: "a", "", " a"
"""

