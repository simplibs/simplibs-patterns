from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.times import ISO_TIME


def test_iso_time_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        ISO_TIME,
        r"(?:[01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](?:\.[0-9]+)?",
        matches=["14:30:05", "14:30:05.123"],
        non_matches=["14:30", "14:30:05.", "", "14:30:05\n", " 14:30:05", "14:30:05 ", "٣٣:٣٣:٣٣"],
        verbose=False,
    )
