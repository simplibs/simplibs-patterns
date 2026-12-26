from typing import Final
from simplibs.regex import EXACTLY
# Outers
from ...characters import DOT
from ...numbers import ZERO_TO_TWO_HUNDRED_FIFTY_FIVE


IPV4_ADDRESS: Final = ZERO_TO_TWO_HUNDRED_FIFTY_FIVE + EXACTLY(DOT + ZERO_TO_TWO_HUNDRED_FIFTY_FIVE, 3)
"""Regex expression matching an IPv4 address.

Init Params:
    (no parameters)

Pattern:
    Four numbers `0`–`255` without leading zeros, separated by dots.

Example:
    IPV4_ADDRESS
    # Matches: "192.168.0.1", "0.0.0.0", "255.255.255.255"
    # Does not match: "256.1.1.1", "1.2.3", "01.2.3.4", "1.2.3.4.5"
"""

