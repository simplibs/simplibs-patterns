from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.times import AM


def test_am_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        AM,
        "AM",
        matches=["AM"],
        non_matches=["PM", "am", "", "AM\n", " AM", "AM "],
        verbose=False,
    )
