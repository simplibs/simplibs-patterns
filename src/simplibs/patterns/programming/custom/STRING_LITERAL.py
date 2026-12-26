from simplibs.regex import (
    Regex,
    CharacterClass,
    Literal,
    NEGATIVE_LOOKAHEAD,
    ANY,
    ZERO_OR_MORE,
    NON_WHITESPACE,
    WHITESPACE,
    BACKSLASH,
    NEWLINE,
)
# Outers
from ...characters import DOUBLE_QUOTE, SINGLE_QUOTE
from ..enums.Language import Language
from .._validations import validate_language


_SINGLE_QUOTED = (
    SINGLE_QUOTE
    + ZERO_OR_MORE(CharacterClass(SINGLE_QUOTE, BACKSLASH, NEWLINE, negate=True) | BACKSLASH + ANY)
    + SINGLE_QUOTE
)
_DOUBLE_QUOTED = (
    DOUBLE_QUOTE
    + ZERO_OR_MORE(CharacterClass(DOUBLE_QUOTE, BACKSLASH, NEWLINE, negate=True) | BACKSLASH + ANY)
    + DOUBLE_QUOTE
)
_BACKTICKED = (
    Literal("`")
    + ZERO_OR_MORE(CharacterClass(Literal("`"), BACKSLASH, negate=True) | BACKSLASH + ANY)
    + Literal("`")
)
# Triple-quoted strings span lines: a class of both halves matches every character, the line break too.
_ANY_WITH_NEWLINE = CharacterClass(WHITESPACE, NON_WHITESPACE)
_TRIPLE_SINGLE = Literal("'''")
_TRIPLE_DOUBLE = Literal('"""')
_CHARACTER_OR_ESCAPE = CharacterClass(BACKSLASH, negate=True) | BACKSLASH + _ANY_WITH_NEWLINE


# The lookahead keeps the closing quotes out of the body, so `fullmatch` cannot join two strings into one.
def _triple_quoted(quotes: Regex) -> Regex:
    return quotes + ZERO_OR_MORE(NEGATIVE_LOOKAHEAD(quotes) + _CHARACTER_OR_ESCAPE) + quotes


_TRIPLE_SINGLE_QUOTED = _triple_quoted(_TRIPLE_SINGLE)
_TRIPLE_DOUBLE_QUOTED = _triple_quoted(_TRIPLE_DOUBLE)
_STRING_LITERALS = {
    Language.PYTHON: _TRIPLE_SINGLE_QUOTED | _TRIPLE_DOUBLE_QUOTED | _SINGLE_QUOTED | _DOUBLE_QUOTED,
    Language.JAVASCRIPT: _SINGLE_QUOTED | _DOUBLE_QUOTED | _BACKTICKED,
}

def STRING_LITERAL(language: Language) -> Regex:
    """Build a regex expression matching a string literal in the given language.

    Init Params:
        language (Language): The programming language whose string syntax is used.

    Pattern:
        A quoted string with backslash escapes: single or double quotes, plus triple quotes (Python)
        or backticks (JavaScript).

    Notes:
        Only triple-quoted and backtick strings may span lines. Prefixes (f, r, b) are not part of the match
        and template-literal interpolation is not examined.

    Example:
        pattern = STRING_LITERAL(Language.PYTHON)
        # Finds "'hi'" in "x = 'hi'"
        # Finds '"a \\" b"' in 'print("a \\" b")'
        # No match in: "x = 1", "'open"
    """

    # 1. Only a Language member selects a table
    validate_language(language)

    # 2. The expression of the chosen language
    return _STRING_LITERALS[language]


_DESIGN_NOTES = """
# STRING_LITERAL — String Syntax per Language

## Purpose
One term for the string literals of a language.

## Order
The triple-quoted alternatives stand first: otherwise `""` would be taken as an empty string at the
start of a docstring.
"""
