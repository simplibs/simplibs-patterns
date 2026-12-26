from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.programming import NUMBER_LITERAL


def test_number_literal_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        NUMBER_LITERAL,
        r"(?:[0-9]+\.[0-9]+|[0-9]+)[eE][+\-]?[0-9]+|[0-9]+\.[0-9]+|[0-9]+",
        matches=["42", "3.14", "1e10", "2.5E-3"],
        non_matches=["", "abc", "1.", "-5", "42\n", " 42", "42 ", "٣٣"],
        verbose=False,
    )
