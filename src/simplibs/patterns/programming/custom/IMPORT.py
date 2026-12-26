from simplibs.regex import (
    Regex,
    Literal,
    ONE_OR_MORE,
    OPTIONAL,
    ZERO_OR_MORE,
)
# Outers
from ...characters import (
    ASTERISK,
    COMMA,
    DOT,
    SPACE,
)
from ...identifiers import IDENTIFIER, NAMESPACE
from ..enums.Language import Language
from .._validations import validate_language
# Inners
from .STRING_LITERAL import STRING_LITERAL


_SPACES = ONE_OR_MORE(SPACE)
_PYTHON_ALIAS = OPTIONAL(_SPACES + Literal("as") + _SPACES + IDENTIFIER)
_PYTHON_ITEM = IDENTIFIER + _PYTHON_ALIAS
_PYTHON_MODULE = NAMESPACE + _PYTHON_ALIAS
_PYTHON_SOURCE = ZERO_OR_MORE(DOT) + NAMESPACE | ONE_OR_MORE(DOT)
_JAVASCRIPT_ITEM = IDENTIFIER + OPTIONAL(_SPACES + Literal("as") + _SPACES + IDENTIFIER)
_JAVASCRIPT_STRING = STRING_LITERAL(Language.JAVASCRIPT)
_NEXT = COMMA + ZERO_OR_MORE(SPACE)
_JAVASCRIPT_NAMED = (
    Literal("{") + ZERO_OR_MORE(SPACE) + _JAVASCRIPT_ITEM
    + ZERO_OR_MORE(_NEXT + _JAVASCRIPT_ITEM)
    + ZERO_OR_MORE(SPACE) + Literal("}")
)
_JAVASCRIPT_NAMESPACE = ASTERISK + _SPACES + Literal("as") + _SPACES + IDENTIFIER
_JAVASCRIPT_DEFAULT = IDENTIFIER + OPTIONAL(
    ZERO_OR_MORE(SPACE) + _NEXT + (_JAVASCRIPT_NAMED | _JAVASCRIPT_NAMESPACE)
)
_IMPORTS = {
    Language.PYTHON: (
        Literal("import") + _SPACES + _PYTHON_MODULE + ZERO_OR_MORE(_NEXT + _PYTHON_MODULE)
        | Literal("from") + _SPACES + _PYTHON_SOURCE + _SPACES + Literal("import") + _SPACES
        + (
            ASTERISK
            | _PYTHON_ITEM + ZERO_OR_MORE(COMMA + ZERO_OR_MORE(SPACE) + _PYTHON_ITEM)
        )
    ),
    Language.JAVASCRIPT: (
        Literal("import") + _SPACES
        + (_JAVASCRIPT_DEFAULT | _JAVASCRIPT_NAMED | _JAVASCRIPT_NAMESPACE)
        + _SPACES + Literal("from") + _SPACES + _JAVASCRIPT_STRING
        | Literal("import") + _SPACES + _JAVASCRIPT_STRING
    ),
}

def IMPORT(language: Language) -> Regex:
    """Build a regex expression matching an import statement in the given language.

    Init Params:
        language (Language): The programming language whose import syntax is used.

    Pattern:
        Python: `import a.b [as c], d` or `from a.b import x [as y], z` (relative dots and `*` allowed).
        JavaScript: `import x from "m"`, `import { a, b as c } from "m"`, `import * as ns from "m"`, `import x, { a } from "m"`, `import x, * as ns from "m"` or `import "m"`.

    Notes:
        Matches one statement on one line. Parenthesised or multi-line imports are not covered.

    Example:
        pattern = IMPORT(Language.PYTHON)
        # Matches: "import os", "import os.path as p", "from os import path", "from . import x"
        # Does not match: "import", "from os", "importos", "import os as"
    """

    # 1. Only a Language member selects a table
    validate_language(language)

    # 2. The expression of the chosen language
    return _IMPORTS[language]


_DESIGN_NOTES = """
# IMPORT — One Import Statement

## Purpose
The single-line import forms of a language. The term stays narrow so that it does not become a
parser of the language.
"""
