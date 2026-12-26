from typing import Final
# Outers
from ...characters import DOT
# Inners
from .DAY import DAY
from .MONTH import MONTH
from .YEAR import YEAR


EUROPEAN_DATE: Final = DAY + DOT + MONTH + DOT + YEAR
"""Regex expression matching a date in day.month.year form.

Init Params:
    (no parameters)

Pattern:
    `DD.MM.YYYY`: `DAY`, `MONTH` and `YEAR`, joined by dots.
    Equivalent regex: `(?:0[1-9]|[1-2][0-9]|3[01])\\.(?:0[1-9]|1[0-2])\\.[0-9]{4}`

Notes:
    Zero-padded only (`30. 9. 2026` and `30.9.2026` are not matched).

Example:
    EUROPEAN_DATE
    # Matches: "30.09.2026", "01.01.1999"
    # Does not match: "30.9.2026", "2026-09-30", "32.01.2026"
"""
