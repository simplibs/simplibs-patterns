from typing import Final
from simplibs.regex import CharacterClass, CharacterRange, Literal
# Outers
from ...characters import (
    AMPERSAND,
    ASTERISK,
    AT_SIGN,
    COLON,
    COMMA,
    DASH,
    DOLLAR,
    DOT,
    EQUALS,
    PERCENT,
    PLUS_SIGN,
    SEMICOLON,
    SINGLE_QUOTE,
    SLASH,
    TILDE,
    UNDERSCORE,
)


URL_CHARACTER: Final = CharacterClass(CharacterRange("a", "z"), CharacterRange("A", "Z"), CharacterRange("0", "9"), DASH, DOT, UNDERSCORE, TILDE, PERCENT, SLASH, COLON, AT_SIGN, EQUALS, Literal("!"), DOLLAR, AMPERSAND, SINGLE_QUOTE, Literal("("), Literal(")"), ASTERISK, PLUS_SIGN, COMMA, SEMICOLON,)
"""Regex expression matching a character allowed in a URL path, query or fragment.

Init Params:
    (no parameters)

Pattern:
    Letters, digits and ``- . _ ~ % / : @ = ! $ & ' ( ) * + , ;``. Excludes `?`, `#` and whitespace.
    Equivalent regex: `[a-zA-Z0-9\\-._~%/:@=!$&'()*+,;]`

Example:
    URL_CHARACTER
    # Matches: "a", "/", "%", "~"
    # Does not match: "?", "#", " ", "ab"
"""

