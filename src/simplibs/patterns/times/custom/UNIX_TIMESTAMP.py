from typing import Final
from simplibs.regex import BETWEEN
# Outers
from ...characters import DECIMAL_DIGIT


UNIX_TIMESTAMP: Final = BETWEEN(DECIMAL_DIGIT, 1, 10)
"""Regex expression matching a Unix timestamp in seconds.

Init Params:
    (no parameters)

Pattern:
    One to ten digits (up to the year 2286).
    Equivalent regex: `[0-9]{1,10}`

Example:
    UNIX_TIMESTAMP
    # Matches: "0", "1790000000", "86400"
    # Does not match: "", "-1", "17900000000", "1.5"
"""
