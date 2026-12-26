from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import ONE_DIGIT_NUMBER


def test_one_digit_number_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        ONE_DIGIT_NUMBER,
        "[0-9]{1}",
        matches=["7"],
        non_matches=["12", "", "7\n", " 7", "7 ", "٣"],
        verbose=False,
    )
