from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import ALPHA_TEXT


def test_alpha_text_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        ALPHA_TEXT,
        "[a-zA-Z]+",
        matches=["abc", "Hello"],
        non_matches=["abc1", "a b", "", "abc\n", " abc", "abc "],
        verbose=False,
    )
