from typing import Final
from simplibs.regex import CharacterClass, Literal


SYMBOL: Final = CharacterClass(Literal("$"), Literal("+"), Literal("<"), Literal("="), Literal(">"), Literal("^"), Literal("`"), Literal("|"), Literal("~"),)
"""Regex expression matching a single symbol character.

Init Params:
    (no parameters)

Pattern:
    Matches one of ``$ + < = > ^ ` | ~``.
    Equivalent regex: `[$+<=>\\^`|~]`

Example:
    SYMBOL
    # Matches: "$", "+", "~"
    # Does not match: "!", "a"
"""

