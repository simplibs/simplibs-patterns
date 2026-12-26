from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.times import TIMEZONE_TIME


def test_timezone_time_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        TIMEZONE_TIME,
        r"(?:[01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](?:\.[0-9]+)?(?:Z|[+\-](?:[01][0-9]|2[0-3]):[0-5][0-9])",
        matches=["14:30:05Z", "14:30:05+02:00"],
        non_matches=["14:30:05", "14:30Z", "", "14:30:05Z\n", " 14:30:05Z", "14:30:05Z ", "٣٣:٣٣:٣٣Z"],
        verbose=False,
    )
