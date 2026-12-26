from typing import Final
from simplibs.regex import (
    CharacterClass,
    ZERO_OR_MORE,
    CARRIAGE_RETURN,
    NEWLINE,
)
# Outers
from ...characters import COMMA


CSV_LINE: Final = ZERO_OR_MORE(CharacterClass(COMMA, CARRIAGE_RETURN, NEWLINE, negate=True)) + ZERO_OR_MORE(COMMA + ZERO_OR_MORE(CharacterClass(COMMA, CARRIAGE_RETURN, NEWLINE, negate=True)))
"""Regex expression matching one line of comma-separated fields.

Init Params:
    (no parameters)

Pattern:
    Fields made of any characters except comma and line breaks, separated by commas. Fields may be empty.
    Equivalent regex: `[^,\\r\\n]*(?:,[^,\\r\\n]*)*`

Notes:
    Simplified: quoted fields that contain commas are not supported.

Example:
    CSV_LINE
    # Matches: "a,b,c", "a,,c", "single", ""
    # Does not match: "a\\nb"
"""


_DESIGN_NOTES = """
# CSV_LINE — Without Quoted Fields

## Purpose
A simple comma-separated line. Quoted fields need escaping rules of their own, which this term
does not carry.
"""
