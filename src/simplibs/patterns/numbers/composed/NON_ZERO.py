from typing import Final
# Outers
from ..custom.NEGATIVE import NEGATIVE
from ..custom.POSITIVE import POSITIVE


NON_ZERO: Final = POSITIVE | NEGATIVE
"""Regex expression matching an integer different from zero.

Init Params:
    (no parameters)

Pattern:
    `POSITIVE` or `NEGATIVE`.
    Equivalent regex: `\\+?0*[1-9][0-9]*|\\-0*[1-9][0-9]*`

Example:
    NON_ZERO
    # Matches: "5", "-5", "+3"
    # Does not match: "0", "-0", ""
"""

