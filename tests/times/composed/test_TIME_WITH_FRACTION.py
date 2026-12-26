from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.times import TIME_WITH_FRACTION


def test_time_with_fraction_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        TIME_WITH_FRACTION,
        r"(?:[01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9]\.[0-9]+",
        matches=["14:30:05.123", "00:00:00.5"],
        non_matches=["14:30:05", "14:30:05.", "", "14:30:05.123\n", " 14:30:05.123", "14:30:05.123 ", "٣٣:٣٣:٣٣.٣٣٣"],
        verbose=False,
    )
