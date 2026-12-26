from typing import Final
from simplibs.regex import Literal
# Outers
from ..pure.URL_SCHEME import URL_SCHEME
# Inners
from .URL_LOCATION import URL_LOCATION


URL: Final = URL_SCHEME + Literal("://") + URL_LOCATION
"""Regex expression matching a URL with a scheme and ://.

Init Params:
    (no parameters)

Pattern:
    A `URL_SCHEME`, `://` and a `URL_LOCATION`.

Notes:
    Only the shape is checked: an all-numeric host such as `999.999.999.999` is accepted as a host name.
    Use `IPV4_ADDRESS` where an address is required.
    URLs without `//` (mailto:, urn:) are `URI`s, not `URL`s.

Example:
    URL
    # Matches: "https://example.com/path?q=1#frag", "ftp://files.example.org", "git+ssh://user@host:22/repo.git"
    # Does not match: "example.com", "http:/example.com", "http://"
"""

