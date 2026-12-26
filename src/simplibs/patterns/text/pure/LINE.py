from typing import Final
from simplibs.regex import ANY, ZERO_OR_MORE


LINE: Final = ZERO_OR_MORE(ANY)
"""Regex expression matching one line of text, possibly empty.

Init Params:
    (no parameters)

Pattern:
    Zero or more characters that are not a line break.
    Equivalent regex: `.*`

Example:
    LINE
    # Matches: "", "one line", "a b c"
    # Does not match: "a\\nb"
"""

