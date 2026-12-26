from typing import Final
from simplibs.regex import CharacterClass, Literal, ZERO_OR_MORE


BRACED_TEXT: Final = Literal("{") + ZERO_OR_MORE(CharacterClass(Literal("{"), Literal("}"), negate=True)) + Literal("}")
"""Regex expression matching text in curly braces.

Init Params:
    (no parameters)

Pattern:
    `{`, any characters that are not curly braces, and `}`.
    Equivalent regex: `\\{[^{}]*\\}`

Notes:
    Not nested: curly braces inside are not allowed.

Example:
    BRACED_TEXT
    # Matches: "{abc}", "{}"
    # Does not match: "abc", "{a{b}}", "{open"
"""

