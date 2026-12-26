from typing import Final
from simplibs.regex import ZERO_OR_MORE
# Outers
from ...characters import QUESTION_MARK
from ..pure.URL_CHARACTER import URL_CHARACTER


FRAGMENT_IDENTIFIER: Final = ZERO_OR_MORE(URL_CHARACTER | QUESTION_MARK)
"""Regex expression matching the text after the # of a URL.

Init Params:
    (no parameters)

Pattern:
    Any number of `URL_CHARACTER`s or `?`.
    Equivalent regex: `(?:[a-zA-Z0-9\\-._~%/:@=!$&'()*+,;]|\\?)*`

Example:
    FRAGMENT_IDENTIFIER
    # Matches: "section-2", "top", ""
    # Does not match: "a b", "#x"
"""

