from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.dates import WEEKDAY_ABBREVIATION


def test_weekday_abbreviation_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        WEEKDAY_ABBREVIATION,
        "Mon|Tue|Wed|Thu|Fri|Sat|Sun",
        matches=["Mon", "Sun"],
        non_matches=["mon", "Monday", "", "Mon\n", " Mon", "Mon "],
        verbose=False,
    )
