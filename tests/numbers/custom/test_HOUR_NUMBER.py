from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import HOUR_NUMBER


def test_hour_number_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        HOUR_NUMBER,
        "[01][0-9]|2[0-3]",
        matches=["00", "09", "19", "23"],
        non_matches=["24", "7", "123", "", "00\n", " 00", "00 ", "٣٣"],
        verbose=False,
    )
