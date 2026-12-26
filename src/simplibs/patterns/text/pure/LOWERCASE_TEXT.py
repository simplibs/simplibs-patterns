from typing import Final
from simplibs.regex import ONE_OR_MORE, LOWERCASE_LETTER


LOWERCASE_TEXT: Final = ONE_OR_MORE(LOWERCASE_LETTER)
"""Regex expression matching text made only of lowercase ASCII letters.

Init Params:
    (no parameters)

Pattern:
    One or more letters `a`–`z`.
    Equivalent regex: `[a-z]+`

Example:
    LOWERCASE_TEXT
    # Matches: "abc", "x"
    # Does not match: "Abc", "abc1", ""
"""

