from typing import Final
from simplibs.regex import ZERO_OR_MORE
# Outers
from ...characters import COMMA
from ..pure.WORD import WORD


COMMA_SEPARATED_TEXT: Final = WORD + ZERO_OR_MORE(COMMA + WORD)
"""Regex expression matching words separated by commas.

Init Params:
    (no parameters)

Pattern:
    A `WORD`, then any number of (comma, `WORD`) pairs, with no spaces.
    Equivalent regex: `\\w+(?:,\\w+)*`

Example:
    COMMA_SEPARATED_TEXT
    # Matches: "a", "a,b,c", "one,two"
    # Does not match: "a, b", "a,,b", "a,", ""
"""

