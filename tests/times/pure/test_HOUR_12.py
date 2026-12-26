from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.times import HOUR_12


def test_hour_12_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        HOUR_12,
        "0[1-9]|1[0-2]",
        matches=["01", "09", "12"],
        non_matches=["00", "13", "1", "", "01\n", " 01", "01 ", "٣٣"],
        verbose=False,
    )
