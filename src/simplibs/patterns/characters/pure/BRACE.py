from typing import Final
from simplibs.regex import CharacterClass, Literal


BRACE: Final = CharacterClass(Literal("{"), Literal("}"))
"""Regex expression matching a single curly brace.

Init Params:
    (no parameters)

Pattern:
    Matches `{` or `}`.
    Equivalent regex: `[{}]`

Example:
    BRACE
    # Matches: "{", "}"
    # Does not match: "(", "{}"
"""

