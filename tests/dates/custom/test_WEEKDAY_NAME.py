from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.dates import WEEKDAY_NAME


def test_weekday_name_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        WEEKDAY_NAME,
        "Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday",
        matches=["Monday", "Sunday"],
        non_matches=["monday", "Mon", "", "Monday\n", " Monday", "Monday "],
        verbose=False,
    )
