from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import MONTH_NUMBER


def test_month_number_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        MONTH_NUMBER,
        "0[1-9]|1[0-2]",
        matches=["01", "09", "10", "12"],
        non_matches=["00", "13", "1", "001", "", "01\n", " 01", "01 ", "٣٣"],
        verbose=False,
    )
