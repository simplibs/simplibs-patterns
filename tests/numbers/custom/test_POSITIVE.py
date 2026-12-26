from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import POSITIVE


def test_positive_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        POSITIVE,
        r"\+?0*[1-9][0-9]*",
        matches=["5", "+5", "007", "100"],
        non_matches=["0", "-5", "00", "5.5", "", "5\n", " 5", "5 ", "٣"],
        verbose=False,
    )
