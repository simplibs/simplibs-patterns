from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import WHITESPACE_TEXT


def test_whitespace_text_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        WHITESPACE_TEXT,
        r"\s+",
        matches=[" ", "\t\n "],
        non_matches=["a", "", " a"],
        verbose=False,
    )
