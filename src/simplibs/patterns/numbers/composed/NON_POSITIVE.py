from typing import Final
# Outers
from ..custom.NEGATIVE import NEGATIVE
from ..custom.ZERO import ZERO


NON_POSITIVE: Final = NEGATIVE | ZERO
"""Regex expression matching an integer less than or equal to zero.

Init Params:
    (no parameters)

Pattern:
    `ZERO` or `NEGATIVE`.
    Equivalent regex: `\\-0*[1-9][0-9]*|[+\\-]?0+`

Example:
    NON_POSITIVE
    # Matches: "0", "-5", "-0"
    # Does not match: "5", "+1", ""
"""


_DESIGN_NOTES = """
# NON_POSITIVE — Why `NEGATIVE` Stands First

## Purpose
Zero or a negative integer. With `ZERO` first, `search` would take only `-0` out of `-05`.
"""
