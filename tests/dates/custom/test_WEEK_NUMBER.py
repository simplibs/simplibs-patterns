from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.dates import WEEK_NUMBER


def test_week_number_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        WEEK_NUMBER,
        "0[1-9]|[1-4][0-9]|5[0-3]",
        matches=["01", "09", "27", "53"],
        non_matches=["00", "54", "5", "100", "", "01\n", " 01", "01 ", "٣٣"],
        verbose=False,
    )
