from typing import Final
from simplibs.regex import Literal, ONE_OR_MORE, OPTIONAL
# Outers
from ...characters import SIGN


ZERO: Final = OPTIONAL(SIGN) + ONE_OR_MORE(Literal("0"))
"""Regex expression matching an integer equal to zero.

Init Params:
    (no parameters)

Pattern:
    An optional sign and one or more zeros.
    Equivalent regex: `[+\\-]?0+`

Example:
    ZERO
    # Matches: "0", "00", "-0", "+0"
    # Does not match: "1", "", "0.0", "10"
"""
