from typing import Final
# Inners
from .HTTPS_URL import HTTPS_URL
from .HTTP_URL import HTTP_URL


WEB_ADDRESS: Final = HTTPS_URL | HTTP_URL
"""Regex expression matching a web address (http or https).

Init Params:
    (no parameters)

Pattern:
    `HTTPS_URL` or `HTTP_URL`.

Example:
    WEB_ADDRESS
    # Matches: "https://example.com", "http://example.com/a"
    # Does not match: "ftp://example.com", "example.com"
"""

