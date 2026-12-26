from typing import Final
# Outers
from ..composed.DATE_TIME import DATE_TIME
from ..composed.TIMEZONE import TIMEZONE


TIMESTAMP: Final = DATE_TIME + TIMEZONE
"""Regex expression matching an ISO 8601 timestamp with a time zone.

Init Params:
    (no parameters)

Pattern:
    A `DATE_TIME` followed by a mandatory `TIMEZONE`.

Example:
    TIMESTAMP
    # Matches: "2026-09-30T14:30:05Z", "2026-09-30T14:30:05+02:00"
    # Does not match: "2026-09-30T14:30:05", "2026-09-30"
"""


_DESIGN_NOTES = """
# TIMESTAMP — a Time Zone Is Required

## Purpose
A moment in time. Without a zone the same text is a `DATE_TIME`, which is why the zone is not
optional here.
"""
