from typing import Final
from simplibs.regex import ONE_OR_MORE
# Outers
from ...characters import DOT
# Inners
from .IDENTIFIER import IDENTIFIER


QUALIFIED_IDENTIFIER: Final = IDENTIFIER + ONE_OR_MORE(DOT + IDENTIFIER)
"""Regex expression matching a dotted identifier with at least two parts.

Init Params:
    (no parameters)

Pattern:
    An `IDENTIFIER` followed by one or more (dot, `IDENTIFIER`) pairs.
    Equivalent regex: `[a-zA-Z_][a-zA-Z0-9_]*(?:\\.[a-zA-Z_][a-zA-Z0-9_]*)+`

Notes:
    Needs at least one dot; use `NAMESPACE` when a single part is also fine.

Example:
    QUALIFIED_IDENTIFIER
    # Matches: "os.path", "a.b.c"
    # Does not match: "os", "os.", "a..b", ".a"
"""

