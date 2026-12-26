from typing import Final
from simplibs.regex import (
    CharacterClass,
    CharacterRange,
    ONE_OR_MORE,
    ZERO_OR_MORE,
)
# Outers
from ...characters import (
    DASH,
    DOT,
    PERCENT,
    PLUS_SIGN,
    UNDERSCORE,
)


_ATOM = ONE_OR_MORE(CharacterClass(CharacterRange("a", "z"), CharacterRange("A", "Z"), CharacterRange("0", "9"), UNDERSCORE, PERCENT, PLUS_SIGN, DASH))

EMAIL_LOCAL_PART: Final = _ATOM + ZERO_OR_MORE(DOT + _ATOM)
"""Regex expression matching the part of an email address before the @.

Init Params:
    (no parameters)

Pattern:
    Runs of letters, digits or ``_ % + -``, separated by single dots.
    Equivalent regex: `[a-zA-Z0-9_%+\\-]+(?:\\.[a-zA-Z0-9_%+\\-]+)*`

Example:
    EMAIL_LOCAL_PART
    # Matches: "john.doe", "user+tag", "a"
    # Does not match: "a@b", "", "a b", ".a", "a.", "a..b"
"""

