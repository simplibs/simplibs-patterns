from typing import Final
# Outers
from ..custom.POSITIVE import POSITIVE
from ..custom.ZERO import ZERO


NON_NEGATIVE: Final = POSITIVE | ZERO
"""Regex expression matching an integer greater than or equal to zero.

Init Params:
    (no parameters)

Pattern:
    `ZERO` or `POSITIVE`.
    Equivalent regex: `\\+?0*[1-9][0-9]*|[+\\-]?0+`

Example:
    NON_NEGATIVE
    # Matches: "0", "5", "+5"
    # Does not match: "-5", "", "1.5"
"""


_DESIGN_NOTES = """
# NON_NEGATIVE — Why `POSITIVE` Stands First

## Purpose
Zero or a positive integer. With `ZERO` first, `search` would take only `00` out of `007`.
"""
