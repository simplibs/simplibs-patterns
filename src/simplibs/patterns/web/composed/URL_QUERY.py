from typing import Final
from simplibs.regex import ZERO_OR_MORE
# Outers
from ...characters import QUESTION_MARK
from ..pure.URL_CHARACTER import URL_CHARACTER


URL_QUERY: Final = QUESTION_MARK + ZERO_OR_MORE(URL_CHARACTER | QUESTION_MARK)
"""Regex expression matching the query part of a URL.

Init Params:
    (no parameters)

Pattern:
    `?` followed by any number of `URL_CHARACTER`s.
    Equivalent regex: `\\?(?:[a-zA-Z0-9\\-._~%/:@=!$&'()*+,;]|\\?)*`

Example:
    URL_QUERY
    # Matches: "?a=1&b=2", "?"
    # Does not match: "a=1", "?a b", "?#x"
"""

