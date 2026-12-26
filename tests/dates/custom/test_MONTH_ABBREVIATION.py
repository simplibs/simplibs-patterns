from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.dates import MONTH_ABBREVIATION


def test_month_abbreviation_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        MONTH_ABBREVIATION,
        "Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec",
        matches=["Jan", "May", "Dec"],
        non_matches=["jan", "Sept", "January", "", "Jan\n", " Jan", "Jan "],
        verbose=False,
    )
