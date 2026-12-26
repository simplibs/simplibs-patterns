from typing import Final
from simplibs.regex import ANY


CHARACTER: Final = ANY
"""Regex expression matching a single character.

Init Params:
    (no parameters)

Pattern:
    Exactly one character of any kind (except a newline, unless the `DOTALL` flag is set).
    Equivalent regex: `.`

Example:
    CHARACTER
    # Matches: "a", "!", " "
    # Does not match: "", "ab"
"""

