from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import FOUR_DIGIT_NUMBER


def test_four_digit_number_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        FOUR_DIGIT_NUMBER,
        "[0-9]{4}",
        matches=["2026", "0001"],
        non_matches=["202", "20260", "", "2026\n", " 2026", "2026 ", "٣٣٣٣"],
        verbose=False,
    )
