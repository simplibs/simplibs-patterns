from typing import Final
from simplibs.regex import CharacterClass, Literal


OPENING_DELIMITER: Final = CharacterClass(Literal("("), Literal("["), Literal("{"), Literal("<"))
"""Regex expression matching an opening bracket.

Init Params:
    (no parameters)

Pattern:
    One of `(`, `[`, `{`, `<`.
    Equivalent regex: `[([{<]`

Example:
    OPENING_DELIMITER
    # Matches: "(", "[", "{", "<"
    # Does not match: ")", "a", "(["
"""

