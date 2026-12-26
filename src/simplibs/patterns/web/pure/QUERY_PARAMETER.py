from typing import Final
from simplibs.regex import (
    CharacterClass,
    CharacterRange,
    ONE_OR_MORE,
    ZERO_OR_MORE,
)
# Outers
from ...characters import (
    AT_SIGN,
    COLON,
    COMMA,
    DASH,
    DOT,
    EQUALS,
    PERCENT,
    PLUS_SIGN,
    SLASH,
    TILDE,
    UNDERSCORE,
)


QUERY_PARAMETER: Final = ONE_OR_MORE(CharacterClass(CharacterRange("a", "z"), CharacterRange("A", "Z"), CharacterRange("0", "9"), UNDERSCORE, DASH, DOT, TILDE, PERCENT, PLUS_SIGN)) + EQUALS + ZERO_OR_MORE(CharacterClass(CharacterRange("a", "z"), CharacterRange("A", "Z"), CharacterRange("0", "9"), UNDERSCORE, DASH, DOT, TILDE, PERCENT, PLUS_SIGN, COMMA, COLON, AT_SIGN, SLASH))
"""Regex expression matching a single key=value query parameter.

Init Params:
    (no parameters)

Pattern:
    A key, `=` and a (possibly empty) value of ASCII characters; neither contains `&` or `=`.
    Other characters are written percent-encoded.
    Equivalent regex: `[a-zA-Z0-9_\\-.~%+]+=[a-zA-Z0-9_\\-.~%+,:@/]*`

Example:
    QUERY_PARAMETER
    # Matches: "page=2", "q=hello+world", "flag="
    # Does not match: "=x", "a b=1", "a=b&c=d"
"""

