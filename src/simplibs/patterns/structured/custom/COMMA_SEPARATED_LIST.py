from typing import Final
from simplibs.regex import CharacterClass, ONE_OR_MORE
# Outers
from ...characters import COMMA
from ..composed.LIST_OF import LIST_OF


COMMA_SEPARATED_LIST: Final = LIST_OF(ONE_OR_MORE(CharacterClass(COMMA, negate=True)), COMMA)
"""Regex expression matching a list of items separated by a comma.

Init Params:
    (no parameters)

Pattern:
    One or more items, each made of any characters except the comma, separated by a comma.
    Equivalent regex: `[^,]+(?:,[^,]+)*`

Notes:
    Items are not further restricted. For typed items use `LIST_OF(item, separator)`.

Example:
    COMMA_SEPARATED_LIST
    # Matches: "a,b,c", "single"
    # Does not match: "", "a,,b", "a,"
"""

