from typing import Final
# Inners
from .URL_PATH import URL_PATH


API_ENDPOINT: Final = URL_PATH
"""Regex expression matching an API endpoint path.

Init Params:
    (no parameters)

Pattern:
    Same expression as `URL_PATH`; the separate name states the intended role.

Example:
    API_ENDPOINT
    # Matches: "/", "/a/b.html", "/path/to/file"
    # Does not match: "a/b", "/a?b", "/a b"
"""

