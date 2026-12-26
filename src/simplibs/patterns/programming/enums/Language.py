from enum import Enum


class Language(Enum):
    """Programming language selector for language-dependent regex expressions.

    Members:
        PYTHON: The Python language.
        JAVASCRIPT: The JavaScript language.

    Example:
        COMMENT(Language.PYTHON)
        # Matches: "# a comment"
        COMMENT(Language.JAVASCRIPT)
        # Matches: "// a comment"
    """

    PYTHON = "python"
    JAVASCRIPT = "javascript"


_DESIGN_NOTES = """
# Language — the Selector of the Language Factories

## Purpose
`COMMENT(Language.PYTHON)`: one term per construct, with the language as a parameter, instead of
one term per language.

## Why an Enum and Not a String
A closed set of members is offered by the editor, and a typo is refused at the call.
"""
