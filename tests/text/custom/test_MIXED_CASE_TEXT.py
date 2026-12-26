from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import MIXED_CASE_TEXT


def test_mixed_case_text_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        MIXED_CASE_TEXT,
        "(?=.*[a-z])(?=.*[A-Z]).+",
        matches=["Hello", "aB", "fooBar!"],
        non_matches=["hello", "HELLO", "123", "", "Hello\n"],
        verbose=False,
    )
