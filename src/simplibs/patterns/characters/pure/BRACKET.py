from typing import Final
from simplibs.regex import CharacterClass, Literal


BRACKET: Final = CharacterClass(Literal("["), Literal("]"))
"""Regex expression matching a single square bracket.

Init Params:
    (no parameters)

Pattern:
    Matches `[` or `]`.
    Equivalent regex: `[[\\]]`

Example:
    BRACKET
    # Matches: "[", "]"
    # Does not match: "(", "[]"
"""

