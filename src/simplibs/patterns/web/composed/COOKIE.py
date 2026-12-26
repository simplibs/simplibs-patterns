from typing import Final
# Outers
from ...characters import EQUALS
from ..pure.COOKIE_NAME import COOKIE_NAME
from ..pure.COOKIE_VALUE import COOKIE_VALUE


COOKIE: Final = COOKIE_NAME + EQUALS + COOKIE_VALUE
"""Regex expression matching a cookie pair.

Init Params:
    (no parameters)

Pattern:
    A `COOKIE_NAME`, `=` and a `COOKIE_VALUE`.
    Equivalent regex: `[a-zA-Z0-9!#$%&'*+\\-.\\^_`|~]+=[a-zA-Z0-9_\\-.~%+/=:]*`

Example:
    COOKIE
    # Matches: "session=abc123", "flag="
    # Does not match: "=x", "name", "a b=c"
"""

