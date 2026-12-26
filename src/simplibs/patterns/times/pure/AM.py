from typing import Final
from simplibs.regex import Literal


AM: Final = Literal("AM")
"""Regex expression matching the AM marker.

Init Params:
    (no parameters)

Pattern:
    The text `AM`.
    Equivalent regex: `AM`

Example:
    AM
    # Matches: "AM"
    # Does not match: "PM", "am"
"""

