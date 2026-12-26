from typing import Final
from simplibs.regex import CharacterClass, ZERO_OR_MORE
# Outers
from ...characters import SINGLE_QUOTE


SINGLE_QUOTED_TEXT: Final = SINGLE_QUOTE + ZERO_OR_MORE(CharacterClass(SINGLE_QUOTE, negate=True)) + SINGLE_QUOTE
"""Regex expression matching text in single quotes.

Init Params:
    (no parameters)

Pattern:
    A `'`, any characters that are not `'`, and a closing `'`.
    Equivalent regex: `'[^']*'`

Notes:
    No escape handling: a quote inside the text always ends it.

Example:
    SINGLE_QUOTED_TEXT
    # Matches: "'hello'", "''"
    # Does not match: "hello", "'a'b'", "'open"
"""

