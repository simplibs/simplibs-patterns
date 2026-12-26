from simplibs.regex import (
    Regex,
    Literal,
    ANY,
    CharacterClass,
    NEGATIVE_LOOKAHEAD,
    ZERO_OR_MORE,
    NON_WHITESPACE,
    WHITESPACE,
)
# Outers
from ...characters import HASH_SIGN
from ..enums.Language import Language
from .._validations import validate_language


# A block comment spans lines: a class of both halves matches every character, the line break too.
# The lookahead keeps `*/` out of the body, so `fullmatch` cannot join two comments into one.
_BLOCK_BODY = ZERO_OR_MORE(NEGATIVE_LOOKAHEAD(Literal("*/")) + CharacterClass(WHITESPACE, NON_WHITESPACE))
_COMMENTS = {
    Language.PYTHON: HASH_SIGN + ZERO_OR_MORE(ANY),
    Language.JAVASCRIPT: Literal("//") + ZERO_OR_MORE(ANY) | Literal("/*") + _BLOCK_BODY + Literal("*/"),
}

def COMMENT(language: Language) -> Regex:
    """Build a regex expression matching a comment in the given language.

    Init Params:
        language (Language): The programming language whose comment syntax is used.

    Pattern:
        Python: from `#` to the end of the line. JavaScript: from `//` to the end of the line, or a
        `/* ... */` block, which may span lines.

    Notes:
        A comment marker inside a string literal is not distinguished from a real one.
        Python docstrings are strings, see `STRING_LITERAL`.

    Example:
        pattern = COMMENT(Language.PYTHON)
        # Regex: \\#.*
        # Finds "# set x" in "x = 1  # set x"
        # No match in: "x = 1"
    """

    # 1. Only a Language member selects a table
    validate_language(language)

    # 2. The expression of the chosen language
    return _COMMENTS[language]


_DESIGN_NOTES = """
# COMMENT — Comment Syntax per Language

## Purpose
One term for the comments of a language. A block comment ends at the first `*/`, as in the language
itself (block comments do not nest).
"""
