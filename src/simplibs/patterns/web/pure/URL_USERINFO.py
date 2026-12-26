from typing import Final
from simplibs.regex import CharacterClass, CharacterRange, ONE_OR_MORE
# Outers
from ...characters import (
    COLON,
    DASH,
    DOT,
    PERCENT,
    TILDE,
    UNDERSCORE,
)


URL_USERINFO: Final = ONE_OR_MORE(CharacterClass(CharacterRange("a", "z"), CharacterRange("A", "Z"), CharacterRange("0", "9"), UNDERSCORE, DASH, DOT, COLON, TILDE, PERCENT))
"""Regex expression matching the user information part of a URL.

Init Params:
    (no parameters)

Pattern:
    ASCII letters, digits, `_`, `-`, `.`, `:`, `~` or `%`, e.g. `user` or `user:password`.
    Equivalent regex: `[a-zA-Z0-9_\\-.:~%]+`

Example:
    URL_USERINFO
    # Matches: "user", "user:pass"
    # Does not match: "", "a@b", "a b"
"""

