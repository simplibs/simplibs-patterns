from typing import Final
from simplibs.regex import Literal
# Outers
from ...formats import IPV6_ADDRESS
from ..pure.HOSTNAME import HOSTNAME


URL_HOST: Final = Literal("[") + IPV6_ADDRESS + Literal("]") | HOSTNAME
"""Regex expression matching the host part of a URL.

Init Params:
    (no parameters)

Pattern:
    An IPv6 address in square brackets, or a `HOSTNAME` (which covers the form of an IPv4 address).

Example:
    URL_HOST
    # Matches: "example.com", "localhost", "192.168.0.1", "[::1]"
    # Does not match: "::1", "[::1", "a..b"
"""


_DESIGN_NOTES = """
# URL_HOST — No Separate IPv4 Alternative

## Purpose
The host part of a URL. An IPv4 alternative in front of `HOSTNAME` would cut a name such as
`1.2.3.4.example.com` after the fourth number; `HOSTNAME` matches the IPv4 form itself.
"""
