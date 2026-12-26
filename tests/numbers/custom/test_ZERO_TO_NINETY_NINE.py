from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import ZERO_TO_NINETY_NINE


def test_zero_to_ninety_nine_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        ZERO_TO_NINETY_NINE,
        "[1-9][0-9]|[0-9]",
        matches=["0", "9", "10", "99"],
        non_matches=["00", "01", "100", "", "0\n", " 0", "0 ", "٣"],
        verbose=False,
    )
