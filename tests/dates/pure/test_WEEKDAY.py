from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.dates import WEEKDAY


def test_weekday_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        WEEKDAY,
        "[1-7]",
        matches=["1", "7"],
        non_matches=["0", "8", "12", "", "1\n", " 1", "1 ", "٣"],
        verbose=False,
    )
