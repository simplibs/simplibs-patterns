from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.times import MERIDIEM


def test_meridiem_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        MERIDIEM,
        "AM|PM",
        matches=["AM", "PM"],
        non_matches=["am", "A.M.", "", "AM\n", " AM", "AM "],
        verbose=False,
    )
