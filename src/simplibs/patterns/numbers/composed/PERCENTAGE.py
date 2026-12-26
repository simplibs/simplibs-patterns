from typing import Final
# Outers
from ...characters import PERCENT
# Inners
from .NUMBER import NUMBER


PERCENTAGE: Final = NUMBER + PERCENT
"""Regex expression matching a number followed by a percent sign.

Init Params:
    (no parameters)

Pattern:
    A `NUMBER` and `%`.
    Equivalent regex: `(?:[0-9]+\\.[0-9]+|[0-9]+)%`

Notes:
    Does not check the 0–100 range.

Example:
    PERCENTAGE
    # Matches: "50%", "12.5%", "0%"
    # Does not match: "50", "%", "-5%"
"""

