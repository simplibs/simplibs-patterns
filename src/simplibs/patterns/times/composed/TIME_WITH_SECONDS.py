from typing import Final
# Outers
from ...characters import COLON
from ..pure.SECOND import SECOND
from ..pure.TIME import TIME


TIME_WITH_SECONDS: Final = TIME + COLON + SECOND
"""Regex expression matching a time in HH:MM:SS form.

Init Params:
    (no parameters)

Pattern:
    A `TIME`, colon, `SECOND`.
    Equivalent regex: `(?:[01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9]`

Example:
    TIME_WITH_SECONDS
    # Matches: "00:00:00", "14:30:05"
    # Does not match: "14:30", "14:30:60"
"""

