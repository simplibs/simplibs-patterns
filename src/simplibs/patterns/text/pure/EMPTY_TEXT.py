from typing import Final
from simplibs.regex import ANY, EXACTLY


EMPTY_TEXT: Final = EXACTLY(ANY, 0)
"""Regex expression matching an empty string.

Init Params:
    (no parameters)

Pattern:
    Matches zero characters — only an empty input.
    Equivalent regex: `.{0}`

Example:
    EMPTY_TEXT
    # Matches: ""
    # Does not match: "a", " "
"""

