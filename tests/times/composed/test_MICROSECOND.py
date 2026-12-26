from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.times import MICROSECOND


def test_microsecond_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        MICROSECOND,
        "[0-9]{6}",
        matches=["000123", "999999"],
        non_matches=["123", "1234567", "", "000123\n", " 000123", "000123 ", "٣٣٣٣٣٣"],
        verbose=False,
    )
