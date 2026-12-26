from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import NON_ZERO


def test_non_zero_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        NON_ZERO,
        r"\+?0*[1-9][0-9]*|\-0*[1-9][0-9]*",
        matches=["5", "-5", "+3"],
        non_matches=["0", "-0", "", "5\n", " 5", "5 ", "٣"],
        verbose=False,
    )
