from typing import Final
from simplibs.regex import CharacterClass
# Outers
from ..pure.MINUS_SIGN import MINUS_SIGN
from ..pure.PLUS_SIGN import PLUS_SIGN


SIGN: Final = CharacterClass(PLUS_SIGN, MINUS_SIGN)
"""Regex expression matching a single sign character.

Init Params:
    (no parameters)

Pattern:
    `PLUS_SIGN` or `MINUS_SIGN` — one of `+` and `-`.
    Equivalent regex: `[+\\-]`

Example:
    SIGN
    # Matches: "+", "-"
    # Does not match: "a", "+-"
"""

