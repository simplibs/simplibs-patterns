from typing import Final
from simplibs.regex import ONE_OR_MORE, ALPHANUMERIC


ALPHANUMERIC_TEXT: Final = ONE_OR_MORE(ALPHANUMERIC)
"""Regex expression matching text made only of ASCII letters and digits.

Init Params:
    (no parameters)

Pattern:
    One or more characters from `a`–`z`, `A`–`Z`, `0`–`9`.
    Equivalent regex: `[a-zA-Z0-9]+`

Example:
    ALPHANUMERIC_TEXT
    # Matches: "abc123", "X"
    # Does not match: "a b", "a_b", ""
"""

