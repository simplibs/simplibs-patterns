from typing import Final
from simplibs.regex import CharacterClass, ZERO_OR_MORE
# Outers
from ...characters import (
    DASH,
    DOT,
    SINGLE_QUOTE,
    SPACE,
    UNICODE_LETTER,
)


DISPLAY_NAME: Final = UNICODE_LETTER + ZERO_OR_MORE(UNICODE_LETTER | CharacterClass(SPACE, DOT, SINGLE_QUOTE, DASH))
"""Regex expression matching a person's display name.

Init Params:
    (no parameters)

Pattern:
    A letter, then letters, spaces, dots, apostrophes or hyphens (any language).
    Equivalent regex: `[^\\W\\d_](?:[^\\W\\d_]|[ .'\\-])*`

Notes:
    Does not allow digits or emoji.

Example:
    DISPLAY_NAME
    # Matches: "Jan Novák", "Mary-Jane O'Neil", "J. R. R. Tolkien"
    # Does not match: "", "123", "_x"
"""

