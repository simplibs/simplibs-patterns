from typing import Final
from simplibs.regex import CharacterClass, CharacterRange, ZERO_OR_MORE
# Outers
from ...characters import (
    COLON,
    DASH,
    DOT,
    EQUALS,
    PERCENT,
    PLUS_SIGN,
    SLASH,
    TILDE,
    UNDERSCORE,
)


COOKIE_VALUE: Final = ZERO_OR_MORE(CharacterClass(CharacterRange("a", "z"), CharacterRange("A", "Z"), CharacterRange("0", "9"), UNDERSCORE, DASH, DOT, TILDE, PERCENT, PLUS_SIGN, SLASH, EQUALS, COLON))
"""Regex expression matching a cookie value.

Init Params:
    (no parameters)

Pattern:
    ASCII letters, digits and ``_``, ``- . ~ % + / = :``; may be empty.
    Equivalent regex: `[a-zA-Z0-9_\\-.~%+/=:]*`

Notes:
    The pattern accepts a conservative subset of the RFC 6265 cookie-octet characters.

Example:
    COOKIE_VALUE
    # Matches: "abc123", "a%20b", "dGVzdA==", ""
    # Does not match: "a b", "a;b", "a,b"
"""

