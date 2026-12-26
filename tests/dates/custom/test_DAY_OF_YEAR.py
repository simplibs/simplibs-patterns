from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.dates import DAY_OF_YEAR


def test_day_of_year_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        DAY_OF_YEAR,
        "00[1-9]|0[1-9][0-9]|[1-2][0-9]{2}|3[0-5][0-9]|36[0-6]",
        matches=["001", "059", "300", "366"],
        non_matches=["000", "367", "1", "0001", "", "001\n", " 001", "001 ", "٣٣٣"],
        verbose=False,
    )
