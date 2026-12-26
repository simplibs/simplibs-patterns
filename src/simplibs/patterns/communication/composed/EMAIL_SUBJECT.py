from typing import Final
from simplibs.regex import Literal, ZERO_OR_MORE
# Outers
from ...characters import SPACE
from ..pure.SUBJECT import SUBJECT


EMAIL_SUBJECT: Final = Literal("Subject:") + ZERO_OR_MORE(SPACE) + SUBJECT
"""Regex expression matching an email Subject header line.

Init Params:
    (no parameters)

Pattern:
    `Subject:`, optional spaces and a `SUBJECT`.
    Equivalent regex: `Subject:\\ *.+`

Notes:
    Case-sensitive; use the `IGNORECASE` flag because header names are case-insensitive.

Example:
    EMAIL_SUBJECT
    # Matches: "Subject: Meeting tomorrow"
    # Does not match: "Subject:", "From: a"
"""

