from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import RATIONAL_NUMBER


def test_rational_number_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        RATIONAL_NUMBER,
        r"[+\-]?[0-9]+/[0-9]+",
        matches=["1/2", "-3/4"],
        non_matches=["1/", "-", "", "1/2\n", " 1/2", "1/2 ", "٣/٣"],
        verbose=False,
    )
