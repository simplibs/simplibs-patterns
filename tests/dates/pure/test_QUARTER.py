from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.dates import QUARTER


def test_quarter_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        QUARTER,
        "Q[1-4]",
        matches=["Q1", "Q4"],
        non_matches=["Q0", "Q5", "1", "", "Q1\n", " Q1", "Q1 ", "Q٣"],
        verbose=False,
    )
