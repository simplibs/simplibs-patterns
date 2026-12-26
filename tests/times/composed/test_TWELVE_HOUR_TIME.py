from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.times import TWELVE_HOUR_TIME


def test_twelve_hour_time_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        TWELVE_HOUR_TIME,
        r"(?:0[1-9]|1[0-2]):[0-5][0-9]\ ?(?:AM|PM)",
        matches=["09:30 AM", "12:00PM"],
        non_matches=["13:00 PM", "09:30", "9:30 AM", "", "09:30 AM\n", " 09:30 AM", "09:30 AM ", "٣٣:٣٣ AM"],
        verbose=False,
    )
