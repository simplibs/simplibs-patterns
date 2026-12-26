from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.times import PM


def test_pm_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        PM,
        "PM",
        matches=["PM"],
        non_matches=["AM", "pm", "", "PM\n", " PM", "PM "],
        verbose=False,
    )
