from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.dates import MONTH_NAME


def test_month_name_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        MONTH_NAME,
        "January|February|March|April|May|June|July|August|September|October|November|December",
        matches=["January", "May", "December"],
        non_matches=["january", "Mar", "Sept", "", "January\n", " January", "January "],
        verbose=False,
    )
