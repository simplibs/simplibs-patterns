from typing import Final
from simplibs.regex import (
    CharacterClass,
    CharacterRange,
    ZERO_OR_MORE,
    LETTER,
)
# Outers
from ...characters import DASH, DOT, PLUS_SIGN


URL_SCHEME: Final = LETTER + ZERO_OR_MORE(CharacterClass(CharacterRange("a", "z"), CharacterRange("A", "Z"), CharacterRange("0", "9"), PLUS_SIGN, DASH, DOT))
"""Regex expression matching a URL scheme.

Init Params:
    (no parameters)

Pattern:
    A letter followed by letters, digits, `+`, `-` or `.`.
    Equivalent regex: `[a-zA-Z][a-zA-Z0-9+\\-.]*`

Example:
    URL_SCHEME
    # Matches: "http", "git+ssh", "a1"
    # Does not match: "1http", "-x", ""
"""

