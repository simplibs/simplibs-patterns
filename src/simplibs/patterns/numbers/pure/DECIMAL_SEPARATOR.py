from typing import Final
# Outers
from ...characters import DOT


DECIMAL_SEPARATOR: Final = DOT
"""Regex expression matching the decimal separator.

Init Params:
    (no parameters)

Pattern:
    Same expression as `DOT`; the separate name states the intended role.

Notes:
    Dot only for now.

Example:
    DECIMAL_SEPARATOR
    # Matches: "."
    # Does not match: "a", ".."
"""

