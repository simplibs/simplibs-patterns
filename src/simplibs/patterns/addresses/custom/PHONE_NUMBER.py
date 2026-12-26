from typing import Final
from simplibs.regex import (
    CharacterClass,
    CharacterRange,
    Literal,
    BETWEEN,
    OPTIONAL,
)
# Outers
from ...characters import (
    DASH,
    DECIMAL_DIGIT,
    PLUS_SIGN,
    SPACE,
)


# Built digit by digit, so that the minimum number of digits is a property of the match itself.
_SEPARATORS = BETWEEN(CharacterClass(SPACE, DASH, Literal("("), Literal(")")), 0, 3)

PHONE_NUMBER: Final = OPTIONAL(PLUS_SIGN) + OPTIONAL(Literal("(")) + DECIMAL_DIGIT + BETWEEN(_SEPARATORS + DECIMAL_DIGIT, 6, 19)
"""Regex expression matching a phone number in a lenient written form.

Init Params:
    (no parameters)

Pattern:
    An optional `+` and `(`, then 7 to 20 digits, with at most three spaces, hyphens or parentheses
    between two of them.
    Equivalent regex: `\\+?\\(?[0-9](?:[ \\-()]{0,3}[0-9]){6,19}`

Notes:
    Lenient on purpose: country rules and the balance of parentheses are not checked.

    Country-specific phone-number grouping and exact digit counts are not validated; the pattern
    accepts a broad written form instead.

Example:
    PHONE_NUMBER
    # Matches: "+420 123 456 789", "(555) 123-4567", "555-1234"
    # Does not match: "12345", "abc", "+", "((((((((1", "1     1"
"""


_DESIGN_NOTES = """
# PHONE_NUMBER — Built Digit by Digit

## Purpose
A lenient phone number. The minimum of seven digits is a property of the match itself; a lookahead
could count digits that lie outside the match.
"""
