from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import DECIMAL_SEPARATOR


def test_decimal_separator_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        DECIMAL_SEPARATOR,
        r"\.",
        matches=["."],
        non_matches=["a", "..", "", ".\n", " .", ". "],
        verbose=False,
    )
