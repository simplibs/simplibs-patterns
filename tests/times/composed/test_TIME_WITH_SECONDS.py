from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.times import TIME_WITH_SECONDS


def test_time_with_seconds_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        TIME_WITH_SECONDS,
        "(?:[01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9]",
        matches=["00:00:00", "14:30:05"],
        non_matches=["14:30", "14:30:60", "", "00:00:00\n", " 00:00:00", "00:00:00 ", "٣٣:٣٣:٣٣"],
        verbose=False,
    )
