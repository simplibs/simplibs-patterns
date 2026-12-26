from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import NUMBER


def test_number_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        NUMBER,
        r"[0-9]+\.[0-9]+|[0-9]+",
        matches=["42", "3.14", "0"],
        non_matches=["", "-1", "1.", "abc", "42\n", " 42", "42 ", "٣٣"],
        verbose=False,
    )
