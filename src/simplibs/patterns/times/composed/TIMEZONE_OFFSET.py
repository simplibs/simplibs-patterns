from typing import Final
# Outers
from ...characters import COLON, SIGN
from ..pure.HOUR import HOUR
from ..pure.MINUTE import MINUTE


TIMEZONE_OFFSET: Final = SIGN + HOUR + COLON + MINUTE
"""Regex expression matching a UTC offset such as +02:00.

Init Params:
    (no parameters)

Pattern:
    `SIGN`, `HOUR`, colon, `MINUTE`.
    Equivalent regex: `[+\\-](?:[01][0-9]|2[0-3]):[0-5][0-9]`

Example:
    TIMEZONE_OFFSET
    # Matches: "+02:00", "-05:30", "+00:00"
    # Does not match: "02:00", "+2:00", "+24:00", "+0200"
"""

