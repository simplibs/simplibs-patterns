from typing import Final
# Outers
from ...characters import SLASH
# Inners
from .INTEGER import INTEGER


FRACTION: Final = INTEGER + SLASH + INTEGER
"""Regex expression matching a fraction written with a slash.

Init Params:
    (no parameters)

Pattern:
    An `INTEGER`, a slash and another `INTEGER`.
    Equivalent regex: `[0-9]+/[0-9]+`

Example:
    FRACTION
    # Matches: "1/2", "22/7"
    # Does not match: "1/", "/2", "1.5/2"
"""

