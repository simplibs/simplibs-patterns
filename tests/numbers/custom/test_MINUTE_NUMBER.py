from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import MINUTE_NUMBER


def test_minute_number_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        MINUTE_NUMBER,
        "[0-5][0-9]",
        matches=["00", "30", "59"],
        non_matches=["60", "5", "123", "", "00\n", " 00", "00 ", "٣٣"],
        verbose=False,
    )
