from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.characters import NON_ZERO_DIGIT


def test_non_zero_digit_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        NON_ZERO_DIGIT,
        "[1-9]",
        matches=["1", "5", "9"],
        non_matches=["0", "a", "12", "", "1\n", " 1", "1 ", "٣"],
        verbose=False,
    )
