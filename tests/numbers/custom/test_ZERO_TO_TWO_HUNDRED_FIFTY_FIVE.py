from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import ZERO_TO_TWO_HUNDRED_FIFTY_FIVE


def test_zero_to_two_hundred_fifty_five_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        ZERO_TO_TWO_HUNDRED_FIFTY_FIVE,
        "25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9][0-9]|[0-9]",
        matches=["0", "9", "10", "199"],
        non_matches=["256", "01", "007", "-1", "", "0\n", " 0", "0 ", "٣"],
        verbose=False,
    )
