from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import THREE_DIGIT_NUMBER


def test_three_digit_number_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        THREE_DIGIT_NUMBER,
        "[0-9]{3}",
        matches=["123", "007"],
        non_matches=["12", "1234", "", "123\n", " 123", "123 ", "٣٣٣"],
        verbose=False,
    )
