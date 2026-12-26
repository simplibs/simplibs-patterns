from simplibs.regex import Regex, Literal, Alternation
# Outers
from ..enums.Language import Language
from .._validations import validate_language


# Longest first: the first alternative that fits wins, so `===` must stand before `==` and `=`.
_PYTHON_OPERATORS = (
    "**=", "//=", ">>=", "<<=", "!=", "%=", "&=", "**", "*=", "+=", "-=", "//", "/=", ":=", "<<",
    "<=", "==", ">=", ">>", "@=", "^=", "|=", "%", "&", "*", "+", "-", "/", "<", "=", ">", "@",
    "^", "|", "~",
)
_JAVASCRIPT_OPERATORS = (
    ">>>=", "!==", "**=", "&&=", "<<=", "===", ">>=", ">>>", "??=", "||=", "!=", "%=", "&&", "&=",
    "**", "*=", "++", "+=", "--", "-=", "/=", "<<", "<=", "==", ">=", ">>", "?.", "??", "^=", "|=",
    "||", "!", "%", "&", "*", "+", "-", "/", "<", "=", ">", "^", "|", "~",
)
_OPERATORS = {
    Language.PYTHON: Alternation(*(Literal(operator) for operator in _PYTHON_OPERATORS)),
    Language.JAVASCRIPT: Alternation(*(Literal(operator) for operator in _JAVASCRIPT_OPERATORS)),
}

def OPERATOR(language: Language) -> Regex:
    """Build a regex expression matching a symbolic operator of the given language.

    Init Params:
        language (Language): The programming language whose operators are used.

    Pattern:
        Arithmetic, comparison, assignment, bitwise and (JavaScript) logical and optional-chaining
        operators, longest first.

    Notes:
        Word operators (`and`, `not`, `in`, `typeof` ...) are keywords, see `KEYWORD`.
        Punctuators such as `->`, `=>`, `.` and the ternary `? :` are not operators here.
        The context is not examined: an operator inside a string or a comment is found too.

    Example:
        pattern = OPERATOR(Language.JAVASCRIPT)
        # Matches: "===", "!==", "&&", "??=", "+"
        # Does not match: "=>", "a", "", "and"
    """

    # 1. Only a Language member selects a table
    validate_language(language)

    # 2. The expression of the chosen language
    return _OPERATORS[language]


_DESIGN_NOTES = """
# OPERATOR — Symbolic Operators per Language

## Purpose
The operators written with symbols. When an operator is added, the tuple stays ordered from the
longest to the shortest.
"""
