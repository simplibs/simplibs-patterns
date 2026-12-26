from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import EXPONENT_PART


def test_exponent_part_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        EXPONENT_PART,
        r"[eE][+\-]?[0-9]+",
        matches=["e10", "E-3", "e+5"],
        non_matches=["e", "10", "e-", "", "e10\n", " e10", "e10 ", "e٣٣"],
        verbose=False,
    )
