from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import DIGIT_TEXT


def test_digit_text_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        DIGIT_TEXT,
        "[0-9]+",
        matches=["0", "2026", "007"],
        non_matches=["1.5", "-1", "", "a1", "0\n", " 0", "0 ", "٣"],
        verbose=False,
    )
