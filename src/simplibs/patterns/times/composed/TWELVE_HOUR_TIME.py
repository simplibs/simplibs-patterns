from typing import Final
from simplibs.regex import OPTIONAL
# Outers
from ...characters import COLON, SPACE
from ..pure.HOUR_12 import HOUR_12
from ..pure.MINUTE import MINUTE
# Inners
from .MERIDIEM import MERIDIEM


TWELVE_HOUR_TIME: Final = HOUR_12 + COLON + MINUTE + OPTIONAL(SPACE) + MERIDIEM
"""Regex expression matching a time in 12-hour form with AM/PM.

Init Params:
    (no parameters)

Pattern:
    `HOUR_12`, colon, `MINUTE`, an optional space and `MERIDIEM`.
    Equivalent regex: `(?:0[1-9]|1[0-2]):[0-5][0-9]\\ ?(?:AM|PM)`

Example:
    TWELVE_HOUR_TIME
    # Matches: "09:30 AM", "12:00PM"
    # Does not match: "13:00 PM", "09:30", "9:30 AM"
"""
