from typing import Final
from simplibs.regex import Literal


QUESTION_MARK: Final = Literal("?")
"""Regex expression matching the question mark character.

Init Params:
    (no parameters)

Pattern:
    Matches exactly one question mark character (`?`), taken literally.
    Equivalent regex: `\\?`

Example:
    QUESTION_MARK
    # Matches: "?"
    # Does not match: "a", "??"
"""

