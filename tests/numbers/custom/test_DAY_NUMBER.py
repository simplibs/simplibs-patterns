from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import DAY_NUMBER


def test_day_number_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        DAY_NUMBER,
        "0[1-9]|[1-2][0-9]|3[01]",
        matches=["01", "15", "29", "31"],
        non_matches=["00", "32", "1", "40", "", "01\n", " 01", "01 ", "٣٣"],
        verbose=False,
    )
