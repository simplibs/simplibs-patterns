from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import PERCENTAGE


def test_percentage_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        PERCENTAGE,
        r"(?:[0-9]+\.[0-9]+|[0-9]+)%",
        matches=["50%", "12.5%", "0%"],
        non_matches=["50", "%", "-5%", "", "50%\n", " 50%", "50% ", "٣٣%"],
        verbose=False,
    )
