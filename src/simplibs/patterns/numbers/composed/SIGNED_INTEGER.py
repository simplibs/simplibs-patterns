from typing import Final
# Outers
from ..pure.INTEGER import INTEGER
# Inners
from .SIGNED import SIGNED


SIGNED_INTEGER: Final = SIGNED(INTEGER)
"""Regex expression matching an integer with an optional sign.

Init Params:
    (no parameters)

Pattern:
    `SIGNED(INTEGER)`.
    Equivalent regex: `[+\\-]?[0-9]+`

Example:
    SIGNED_INTEGER
    # Matches: "7", "-7", "+7"
    # Does not match: "-", "7-", ""
"""

