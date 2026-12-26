from typing import Final
from simplibs.regex import CharacterClass, ZERO_OR_MORE
# Outers
from ...characters import DOUBLE_QUOTE


DOUBLE_QUOTED_TEXT: Final = DOUBLE_QUOTE + ZERO_OR_MORE(CharacterClass(DOUBLE_QUOTE, negate=True)) + DOUBLE_QUOTE
"""Regex expression matching text in double quotes.

Init Params:
    (no parameters)

Pattern:
    A `"`, any characters that are not `"`, and a closing `"`.
    Equivalent regex: `"[^"]*"`

Notes:
    No escape handling: a quote inside the text always ends it.

Example:
    DOUBLE_QUOTED_TEXT
    # Matches: '"hello"', '""'
    # Does not match: "hello", '"a"b"', '"open'
"""

