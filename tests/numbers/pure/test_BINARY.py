from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import BINARY


def test_binary_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        BINARY,
        "0[bB][01]+",
        matches=["0b101", "0B1"],
        non_matches=["0b", "0b2", "101", "", "0b101\n", " 0b101", "0b101 ", "٣b٣٣٣"],
        verbose=False,
    )
