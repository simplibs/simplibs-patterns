from typing import Final
from simplibs.regex import Literal


PM: Final = Literal("PM")
"""Regex expression matching the PM marker.

Init Params:
    (no parameters)

Pattern:
    The text `PM`.
    Equivalent regex: `PM`

Example:
    PM
    # Matches: "PM"
    # Does not match: "AM", "pm"
"""

