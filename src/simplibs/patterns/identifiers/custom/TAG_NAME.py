from typing import Final
from simplibs.regex import (
    CharacterClass,
    CharacterRange,
    ZERO_OR_MORE,
    LETTER,
)
# Outers
from ...characters import DASH


TAG_NAME: Final = LETTER + ZERO_OR_MORE(CharacterClass(CharacterRange("a", "z"), CharacterRange("A", "Z"), CharacterRange("0", "9"), DASH))
"""Regex expression matching a markup tag name.

Init Params:
    (no parameters)

Pattern:
    A letter, then letters, digits or hyphens (e.g. `div`, `h1`, `my-element`).
    Equivalent regex: `[a-zA-Z][a-zA-Z0-9\\-]*`

Notes:
    Covers HTML-style names. XML names may also contain `:`, `.` and `_`.

Example:
    TAG_NAME
    # Matches: "div", "h1", "my-element"
    # Does not match: "1div", "-x", "", "a_b"
"""
