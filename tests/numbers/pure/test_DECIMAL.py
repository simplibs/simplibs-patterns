from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import DECIMAL


def test_decimal_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        DECIMAL,
        r"[0-9]+\.[0-9]+",
        matches=["3.14", "0.5", "10.000"],
        non_matches=["3", ".5", "3.", "3,14", "", "3.14\n", " 3.14", "3.14 ", "٣.٣٣"],
        verbose=False,
    )
