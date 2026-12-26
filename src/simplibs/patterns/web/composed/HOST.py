from typing import Final
# Outers
from ...formats import IPV6_ADDRESS
from ..pure.HOSTNAME import HOSTNAME


HOST: Final = IPV6_ADDRESS | HOSTNAME
"""Regex expression matching a host: IPv4, IPv6 or host name.

Init Params:
    (no parameters)

Pattern:
    `IPV6_ADDRESS` or `HOSTNAME` (which covers the form of an IPv4 address).

Example:
    HOST
    # Matches: "example.com", "localhost", "192.168.0.1", "::1"
    # Does not match: "-x", "a..b", ""
"""


_DESIGN_NOTES = """
# HOST — IPv6 Before the Host Name

## Purpose
A host of any kind. `IPV6_ADDRESS` stands first, because the first group of an address is also a
valid host name. IPv4 has no alternative of its own, see `URL_HOST`.
"""
