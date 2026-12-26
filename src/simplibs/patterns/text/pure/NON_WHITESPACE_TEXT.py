from typing import Final
from simplibs.regex import ONE_OR_MORE, NON_WHITESPACE


NON_WHITESPACE_TEXT: Final = ONE_OR_MORE(NON_WHITESPACE)
"""Regex expression matching text without any whitespace.

Init Params:
    (no parameters)

Pattern:
    One or more non-whitespace characters.
    Equivalent regex: `\\S+`

Example:
    NON_WHITESPACE_TEXT
    # Matches: "abc", "a-b!"
    # Does not match: "a b", ""
"""

