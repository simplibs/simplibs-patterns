from simplibs.regex import Regex
# Outers
from ...text import WHOLE_WORD
from ..enums.Language import Language
from .._validations import validate_language


_BOOLEAN_LITERALS = {
    Language.PYTHON: WHOLE_WORD("True") | WHOLE_WORD("False"),
    Language.JAVASCRIPT: WHOLE_WORD("true") | WHOLE_WORD("false"),
}

def BOOLEAN_LITERAL(language: Language) -> Regex:
    """Build a regex expression matching a boolean literal in the given language.

    Init Params:
        language (Language): The programming language whose boolean literals are used.

    Pattern:
        `True` / `False` for Python, `true` / `false` for JavaScript, as whole words.

    Example:
        pattern = BOOLEAN_LITERAL(Language.PYTHON)
        # Regex: \\bTrue\\b|\\bFalse\\b
        # Finds "True" in "flag = True"
        # No match in: "flag = true", "Truely"
    """

    # 1. Only a Language member selects a table
    validate_language(language)

    # 2. The expression of the chosen language
    return _BOOLEAN_LITERALS[language]

