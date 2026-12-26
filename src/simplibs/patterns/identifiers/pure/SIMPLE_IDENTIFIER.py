from typing import Final
# Inners
from .IDENTIFIER import IDENTIFIER


SIMPLE_IDENTIFIER: Final = IDENTIFIER
"""Regex expression matching a simple (unqualified) identifier.

Init Params:
    (no parameters)

Pattern:
    Same expression as `IDENTIFIER`; the separate name states the intended role.

Example:
    SIMPLE_IDENTIFIER
    # Matches: "name", "_private", "snake_case_2", "X"
    # Does not match: "2fast", "with-dash", "", "a b"
"""

