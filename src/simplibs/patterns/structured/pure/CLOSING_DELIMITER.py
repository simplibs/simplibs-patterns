from typing import Final
from simplibs.regex import CharacterClass, Literal


CLOSING_DELIMITER: Final = CharacterClass(Literal(")"), Literal("]"), Literal("}"), Literal(">"))
"""Regex expression matching a closing bracket.

Init Params:
    (no parameters)

Pattern:
    One of `)`, `]`, `}`, `>`.
    Equivalent regex: `[)\\]}>]`

Example:
    CLOSING_DELIMITER
    # Matches: ")", "]", "}", ">"
    # Does not match: "(", "a", "])"
"""

