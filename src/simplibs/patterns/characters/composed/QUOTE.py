from typing import Final
from simplibs.regex import CharacterClass
# Outers
from ..pure.DOUBLE_QUOTE import DOUBLE_QUOTE
from ..pure.SINGLE_QUOTE import SINGLE_QUOTE


QUOTE: Final = CharacterClass(SINGLE_QUOTE, DOUBLE_QUOTE)
"""Regex expression matching a single quote character of either kind.

Init Params:
    (no parameters)

Pattern:
    `SINGLE_QUOTE` or `DOUBLE_QUOTE` — one of `'` and `"`.
    Equivalent regex: `['"]`

Example:
    QUOTE
    # Matches: "'", '"'
    # Does not match: "a", "''"
"""

