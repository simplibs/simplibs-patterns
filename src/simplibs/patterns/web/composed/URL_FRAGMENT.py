from typing import Final
# Outers
from ...characters import HASH_SIGN
# Inners
from .FRAGMENT_IDENTIFIER import FRAGMENT_IDENTIFIER


URL_FRAGMENT: Final = HASH_SIGN + FRAGMENT_IDENTIFIER
"""Regex expression matching the fragment part of a URL.

Init Params:
    (no parameters)

Pattern:
    `#` followed by a `FRAGMENT_IDENTIFIER`.
    Equivalent regex: `\\#(?:[a-zA-Z0-9\\-._~%/:@=!$&'()*+,;]|\\?)*`

Example:
    URL_FRAGMENT
    # Matches: "#top", "#section-2", "#"
    # Does not match: "top", "#a b"
"""

