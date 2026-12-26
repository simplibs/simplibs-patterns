from typing import Final
from simplibs.regex import CharacterClass, ONE_OR_MORE, TAB
# Outers
from ..composed.LIST_OF import LIST_OF


TAB_SEPARATED_LIST: Final = LIST_OF(ONE_OR_MORE(CharacterClass(TAB, negate=True)), TAB)
"""Regex expression matching a list of items separated by a tab.

Init Params:
    (no parameters)

Pattern:
    One or more items, each made of any characters except the tab, separated by a tab.
    Equivalent regex: `[^\\t]+(?:\\t[^\\t]+)*`

Notes:
    Items are not further restricted. For typed items use `LIST_OF(item, separator)`.

Example:
    TAB_SEPARATED_LIST
    # Matches: "a\\tb\\tc", "single"
    # Does not match: "", "a\\t\\tb"
"""

