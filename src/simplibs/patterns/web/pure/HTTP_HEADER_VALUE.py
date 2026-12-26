from typing import Final
from simplibs.regex import (
    CharacterClass,
    CharacterRange,
    ZERO_OR_MORE,
    TAB,
)


HTTP_HEADER_VALUE: Final = ZERO_OR_MORE(CharacterClass(TAB, CharacterRange(" ", "~")))
"""Regex expression matching an HTTP header field value.

Init Params:
    (no parameters)

Pattern:
    Printable ASCII characters and tabs; may be empty.
    Equivalent regex: `[\\t -~]*`

Notes:
    Only printable ASCII characters and tabs are matched; obsolete line folding and non-ASCII header
    bytes are not supported.

Example:
    HTTP_HEADER_VALUE
    # Matches: "text/html; charset=utf-8", ""
    # Does not match: "a\\nb"
"""

