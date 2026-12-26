from typing import Final
from simplibs.regex import ZERO_OR_MORE
# Outers
from ...characters import DOT
# Inners
from .IDENTIFIER import IDENTIFIER


NAMESPACE: Final = IDENTIFIER + ZERO_OR_MORE(DOT + IDENTIFIER)
"""Regex expression matching a namespace path of one or more parts.

Init Params:
    (no parameters)

Pattern:
    An `IDENTIFIER` followed by any number of (dot, `IDENTIFIER`) pairs.
    Equivalent regex: `[a-zA-Z_][a-zA-Z0-9_]*(?:\\.[a-zA-Z_][a-zA-Z0-9_]*)*`

Example:
    NAMESPACE
    # Matches: "std", "std.io", "a.b.c"
    # Does not match: "", "a.", "1a"
"""

