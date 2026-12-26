from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import FRACTIONAL_PART


def test_fractional_part_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        FRACTIONAL_PART,
        "[0-9]+",
        matches=["0", "42", "007"],
        non_matches=["", "-5", "4.2", "abc", "0\n", " 0", "0 ", "٣"],
        verbose=False,
    )
