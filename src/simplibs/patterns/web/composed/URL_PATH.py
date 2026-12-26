from typing import Final
from simplibs.regex import ZERO_OR_MORE
# Outers
from ...characters import SLASH
from ..pure.URL_CHARACTER import URL_CHARACTER


URL_PATH: Final = SLASH + ZERO_OR_MORE(URL_CHARACTER)
"""Regex expression matching the path part of a URL.

Init Params:
    (no parameters)

Pattern:
    A slash followed by any number of `URL_CHARACTER`s.
    Equivalent regex: `/[a-zA-Z0-9\\-._~%/:@=!$&'()*+,;]*`

Example:
    URL_PATH
    # Matches: "/", "/a/b.html", "/path/to/file"
    # Does not match: "a/b", "/a?b", "/a b"
"""

