from typing import Final
# Inners
from .DOMAIN_LABEL import DOMAIN_LABEL


SUBDOMAIN: Final = DOMAIN_LABEL
"""Regex expression matching a subdomain label.

Init Params:
    (no parameters)

Pattern:
    Same expression as `DOMAIN_LABEL`; the separate name states the intended role.

Example:
    SUBDOMAIN
    # Matches: "example", "a", "my-site", "a1"
    # Does not match: "-a", "a-", "", "a_b"
"""

