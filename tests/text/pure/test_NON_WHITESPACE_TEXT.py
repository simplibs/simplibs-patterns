from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import NON_WHITESPACE_TEXT


def test_non_whitespace_text_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        NON_WHITESPACE_TEXT,
        r"\S+",
        matches=["abc", "a-b!"],
        non_matches=["a b", "", "abc\n", " abc", "abc "],
        verbose=False,
    )
