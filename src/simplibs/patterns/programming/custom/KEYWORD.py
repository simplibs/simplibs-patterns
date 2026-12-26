from simplibs.regex import (
    Regex,
    Literal,
    Alternation,
    WORD_BOUNDARY,
)
# Outers
from ..enums.Language import Language
from .._validations import validate_language


_PYTHON_KEYWORDS = ("False", "None", "True", "and", "as", "assert", "async", "await", "break", "class", "continue", "def", "del", "elif", "else", "except", "finally", "for", "from", "global", "if", "import", "in", "is", "lambda", "nonlocal", "not", "or", "pass", "raise", "return", "try", "while", "with", "yield")
_JAVASCRIPT_KEYWORDS = ("async", "await", "break", "case", "catch", "class", "const", "continue", "debugger", "default", "delete", "do", "else", "enum", "export", "extends", "false", "finally", "for", "function", "if", "import", "in", "instanceof", "let", "new", "null", "return", "static", "super", "switch", "this", "throw", "true", "try", "typeof", "var", "void", "while", "with", "yield")
_KEYWORDS = {
    Language.PYTHON: WORD_BOUNDARY + Alternation(*(Literal(word) for word in _PYTHON_KEYWORDS)) + WORD_BOUNDARY,
    Language.JAVASCRIPT: WORD_BOUNDARY + Alternation(*(Literal(word) for word in _JAVASCRIPT_KEYWORDS)) + WORD_BOUNDARY,
}

def KEYWORD(language: Language) -> Regex:
    """Build a regex expression matching a reserved keyword of the given language.

    Init Params:
        language (Language): The programming language whose keywords are used.

    Pattern:
        Any reserved word of the language, as a whole word.

    Notes:
        Reserved words, including the literals (`True`, `None`, `null` ...). Soft keywords (Python `match`, `case`, `type`)
        are not included.

    Example:
        pattern = KEYWORD(Language.PYTHON)
        # Finds "def" in "def main():"
        # Finds "lambda" in "x = lambda: 0"
        # No match in: "define", "x = 1"
    """

    # 1. Only a Language member selects a table
    validate_language(language)

    # 2. The expression of the chosen language
    return _KEYWORDS[language]


_DESIGN_NOTES = """
# KEYWORD — Reserved Words per Language

## Purpose
The reserved words, literals included. The tables depend on the version of the language, so they
are written out in the file.
"""
