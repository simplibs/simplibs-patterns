from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import ZERO


def test_zero_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        ZERO,
        r"[+\-]?0+",
        matches=["0", "00", "-0", "+0"],
        non_matches=["1", "", "0.0", "10", "0\n", " 0", "0 ", "٣"],
        verbose=False,
    )
