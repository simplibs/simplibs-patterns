from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import INTEGER


def test_integer_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        INTEGER,
        "[0-9]+",
        matches=["0", "42", "007"],
        non_matches=["", "-5", "4.2", "abc", "0\n", " 0", "0 ", "٣"],
        verbose=False,
    )
