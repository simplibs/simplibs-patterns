from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import ZERO_TO_NINE


def test_zero_to_nine_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        ZERO_TO_NINE,
        "[0-9]",
        matches=["0", "7", "9"],
        non_matches=["a", "42", "٣", "", "0\n", " 0", "0 "],
        verbose=False,
    )
