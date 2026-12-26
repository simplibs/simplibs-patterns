from typing import Final
# Outers
from ...characters import DOT
# Inners
from .INTEGER import INTEGER


DECIMAL: Final = INTEGER + DOT + INTEGER
"""Regex expression matching an unsigned decimal number with a dot.

Init Params:
    (no parameters)

Pattern:
    An `INTEGER`, a dot and another `INTEGER`.
    Equivalent regex: `[0-9]+\\.[0-9]+`

Example:
    DECIMAL
    # Matches: "3.14", "0.5", "10.000"
    # Does not match: "3", ".5", "3.", "3,14"
"""
