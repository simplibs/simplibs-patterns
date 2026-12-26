from typing import Final
from simplibs.regex import ONE_OR_MORE, NEWLINE
# Outers
from ..pure.LINE import LINE


MULTILINE_TEXT: Final = LINE + ONE_OR_MORE(NEWLINE + LINE)
"""Regex expression matching text spanning two or more lines.

Init Params:
    (no parameters)

Pattern:
    A `LINE`, then one or more (newline, `LINE`) pairs.
    Equivalent regex: `.*(?:\\n.*)+`

Example:
    MULTILINE_TEXT
    # Matches: "a\\nb", "a\\n\\nb", "x\\ny\\nz"
    # Does not match: "single line", ""
"""

