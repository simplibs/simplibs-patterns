from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.communication import DISPLAY_NAME


def test_display_name_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        DISPLAY_NAME,
        r"[^\W\d_](?:[^\W\d_]|[ .'\-])*",
        matches=["Jan Novák", "Mary-Jane O'Neil", "J. R. R. Tolkien"],
        non_matches=["", "123", "_x", "Jan Novák\n", " Jan Novák"],
        verbose=False,
    )
