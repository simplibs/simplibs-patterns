from typing import Final
from simplibs.regex import ZERO_OR_MORE
# Outers
from ...characters import DOT
# Inners
from .DOMAIN_LABEL import DOMAIN_LABEL


HOSTNAME: Final = DOMAIN_LABEL + ZERO_OR_MORE(DOT + DOMAIN_LABEL)
"""Regex expression matching a host name of one or more labels.

Init Params:
    (no parameters)

Pattern:
    A `DOMAIN_LABEL` followed by any number of (dot, `DOMAIN_LABEL`) pairs.
    Equivalent regex: `[a-zA-Z0-9](?:[a-zA-Z0-9\\-]{0,61}[a-zA-Z0-9])?(?:\\.[a-zA-Z0-9](?:[a-zA-Z0-9\\-]{0,61}[a-zA-Z0-9])?)*`

Notes:
    Only the shape is checked: an all-numeric host such as `999.999.999.999` is accepted as a host name.
    Use `IPV4_ADDRESS` where an address is required.

Example:
    HOSTNAME
    # Matches: "localhost", "example.com", "my-server.local"
    # Does not match: "-a", "a..b", ""
"""

