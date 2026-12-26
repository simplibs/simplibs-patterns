from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import UPPERCASE_TEXT


def test_uppercase_text_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        UPPERCASE_TEXT,
        "[A-Z]+",
        matches=["ABC", "X"],
        non_matches=["aBC", "ABC1", "", "ABC\n", " ABC", "ABC "],
        verbose=False,
    )
