# Composed:
from .composed.NUMBER_LITERAL import NUMBER_LITERAL
# Custom:
from .custom.OPERATOR import OPERATOR
from .custom.COMMENT import COMMENT
from .custom.STRING_LITERAL import STRING_LITERAL
from .custom.BOOLEAN_LITERAL import BOOLEAN_LITERAL
from .custom.NULL_LITERAL import NULL_LITERAL
from .custom.KEYWORD import KEYWORD
from .custom.IMPORT import IMPORT
# Enums:
from .enums.Language import Language

__all__ = [
    # composed
    "NUMBER_LITERAL",
    # custom
    "OPERATOR",
    "COMMENT",
    "STRING_LITERAL",
    "BOOLEAN_LITERAL",
    "NULL_LITERAL",
    "KEYWORD",
    "IMPORT",
    # enums
    "Language",
]


_DESIGN_NOTES = """
# Programming Patterns Sub-Package

## Purpose
Source-code constructs that depend on the language — comments, strings, keywords, imports, literals — selected with a `Language` enum, plus a language-neutral numeric literal.

## Layout
`composed/` combinations of other terms and parametrized factories · `custom/` terms that needed a semantic decision · `enums/` selector enums · `_validations/` argument checks

## Internal Components Registry

| Component         | Type             | Description                                         |
| :---------------- | :--------------- | :-------------------------------------------------- |
| `Language`        | Enum             | Programming language selector.                      |
| `OPERATOR`        | Factory          | Builds a symbolic operator of the given language.   |
| `NUMBER_LITERAL`  | Regex Expression | An unsigned numeric literal.                        |
| `COMMENT`         | Factory          | Builds a comment in the given language.          |
| `STRING_LITERAL`  | Factory          | Builds a string literal in the given language.      |
| `BOOLEAN_LITERAL` | Factory          | Builds a boolean literal in the given language.     |
| `NULL_LITERAL`    | Factory          | Builds the null literal of the given language.      |
| `KEYWORD`         | Factory          | Builds a reserved keyword of the given language.    |
| `IMPORT`          | Factory          | Builds an import statement in the given language.   |
| `_validations`    | Sub-Package      | Argument checks of the factories.                   |
| `composed` | Folder | Explicit combinations of other terms, and parametrized factories. |
| `custom` | Folder | Terms that needed a semantic decision (ranges, locales, languages). |
| `enums` | Folder | Selector enums of the parametrized factories. |

## Domain Folder: `__all__`
The domain is imported on its own, so it defines `__all__`: every term of its sub-folders.
"""
