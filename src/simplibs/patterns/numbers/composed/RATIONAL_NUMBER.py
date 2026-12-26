from typing import Final
# Outers
from ..pure.FRACTION import FRACTION
# Inners
from .SIGNED import SIGNED


RATIONAL_NUMBER: Final = SIGNED(FRACTION)
"""Regex expression matching a fraction with an optional sign.

Init Params:
    (no parameters)

Pattern:
    `SIGNED(FRACTION)`.
    Equivalent regex: `[+\\-]?[0-9]+/[0-9]+`

Example:
    RATIONAL_NUMBER
    # Matches: "1/2", "-3/4"
    # Does not match: "1/", "-"
"""

