from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.times import UTC_TIME


def test_utc_time_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        UTC_TIME,
        r"(?:[01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](?:\.[0-9]+)?Z",
        matches=["14:30:05Z", "14:30:05.123Z"],
        non_matches=["14:30:05", "14:30:05+00:00", "", "14:30:05Z\n", " 14:30:05Z", "14:30:05Z ", "٣٣:٣٣:٣٣Z"],
        verbose=False,
    )
