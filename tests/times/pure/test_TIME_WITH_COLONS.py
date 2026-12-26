from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.times import TIME_WITH_COLONS


def test_time_with_colons_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        TIME_WITH_COLONS,
        "(?:[01][0-9]|2[0-3]):[0-5][0-9]",
        matches=["00:00", "14:30", "23:59"],
        non_matches=["24:00", "7:30", "14:60", "1430", "", "00:00\n", " 00:00", "00:00 ", "٣٣:٣٣"],
        verbose=False,
    )
