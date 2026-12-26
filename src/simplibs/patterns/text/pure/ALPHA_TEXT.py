from typing import Final
from simplibs.regex import ONE_OR_MORE, LETTER


ALPHA_TEXT: Final = ONE_OR_MORE(LETTER)
"""Regex expression matching text made only of ASCII letters.

Init Params:
    (no parameters)

Pattern:
    One or more ASCII letters.
    Equivalent regex: `[a-zA-Z]+`

Example:
    ALPHA_TEXT
    # Matches: "abc", "Hello"
    # Does not match: "abc1", "a b", ""
"""

