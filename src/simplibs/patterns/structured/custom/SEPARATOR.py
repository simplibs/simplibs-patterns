from typing import Final
from simplibs.regex import CharacterClass, TAB
# Outers
from ...characters import (
    COMMA,
    PIPE,
    SEMICOLON,
    SPACE,
)


SEPARATOR: Final = CharacterClass(COMMA, SEMICOLON, PIPE, TAB, SPACE)
"""Regex expression matching a common separator character.

Init Params:
    (no parameters)

Pattern:
    One of comma, semicolon, pipe, tab or space.
    Equivalent regex: `[,;|\\t ]`

Example:
    SEPARATOR
    # Matches: ",", ";", "|", "\\t"
    # Does not match: "a", "::", ""
"""
