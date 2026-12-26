from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import EXPONENT


def test_exponent_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        EXPONENT,
        "[eE]",
        matches=["e", "E"],
        non_matches=["x", "ee", "", "e\n", " e", "e "],
        verbose=False,
    )
