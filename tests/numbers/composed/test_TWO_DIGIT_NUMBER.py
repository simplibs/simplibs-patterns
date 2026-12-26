from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import TWO_DIGIT_NUMBER


def test_two_digit_number_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        TWO_DIGIT_NUMBER,
        "[0-9]{2}",
        matches=["12", "07"],
        non_matches=["1", "123", "", "12\n", " 12", "12 ", "٣٣"],
        verbose=False,
    )
