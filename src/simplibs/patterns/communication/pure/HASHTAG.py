from typing import Final
from simplibs.regex import ONE_OR_MORE, WORD_CHARACTER
# Outers
from ...characters import HASH_SIGN


HASHTAG: Final = HASH_SIGN + ONE_OR_MORE(WORD_CHARACTER)
"""Regex expression matching a hashtag.

Init Params:
    (no parameters)

Pattern:
    `#` followed by one or more word characters (Unicode-aware).
    Equivalent regex: `\\#\\w+`

Example:
    HASHTAG
    # Matches: "#python", "#2026", "#ahoj_světe"
    # Does not match: "python", "#", "# tag"
"""

