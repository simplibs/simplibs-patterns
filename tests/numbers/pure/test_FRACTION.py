from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import FRACTION


def test_fraction_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        FRACTION,
        "[0-9]+/[0-9]+",
        matches=["1/2", "22/7"],
        non_matches=["1/", "/2", "1.5/2", "", "1/2\n", " 1/2", "1/2 ", "٣/٣"],
        verbose=False,
    )
