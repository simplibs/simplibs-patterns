from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.characters import BINARY_DIGIT


def test_binary_digit_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        BINARY_DIGIT,
        "[01]",
        matches=["0", "1"],
        non_matches=["2", "01", "", "0\n", " 0", "0 ", "٣"],
        verbose=False,
    )
