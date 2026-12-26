from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.characters import DECIMAL_DIGIT


def test_decimal_digit_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        DECIMAL_DIGIT,
        "[0-9]",
        matches=["0", "7", "9"],
        non_matches=["a", "42", "٣", "", "0\n", " 0", "0 "],
        verbose=False,
    )
