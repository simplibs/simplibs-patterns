from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import ALPHANUMERIC_TEXT


def test_alphanumeric_text_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        ALPHANUMERIC_TEXT,
        "[a-zA-Z0-9]+",
        matches=["abc123", "X"],
        non_matches=["a b", "a_b", "", "abc123\n", " abc123", "abc123 ", "abc٣٣٣"],
        verbose=False,
    )
