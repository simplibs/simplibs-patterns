from typing import Final
from simplibs.regex import ONE_OR_MORE, UPPERCASE_LETTER


UPPERCASE_TEXT: Final = ONE_OR_MORE(UPPERCASE_LETTER)
"""Regex expression matching text made only of uppercase ASCII letters.

Init Params:
    (no parameters)

Pattern:
    One or more letters `A`–`Z`.
    Equivalent regex: `[A-Z]+`

Example:
    UPPERCASE_TEXT
    # Matches: "ABC", "X"
    # Does not match: "aBC", "ABC1", ""
"""

