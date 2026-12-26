from typing import Final
from simplibs.regex import CharacterClass, Literal


PARENTHESIS: Final = CharacterClass(Literal("("), Literal(")"))
"""Regex expression matching a single parenthesis.

Init Params:
    (no parameters)

Pattern:
    Matches `(` or `)`.
    Equivalent regex: `[()]`

Example:
    PARENTHESIS
    # Matches: "(", ")"
    # Does not match: "[", "()"
"""

