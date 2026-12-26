from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import LOWERCASE_TEXT


def test_lowercase_text_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        LOWERCASE_TEXT,
        "[a-z]+",
        matches=["abc", "x"],
        non_matches=["Abc", "abc1", "", "abc\n", " abc", "abc "],
        verbose=False,
    )
