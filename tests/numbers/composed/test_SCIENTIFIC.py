from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import SCIENTIFIC


def test_scientific_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        SCIENTIFIC,
        r"(?:[0-9]+\.[0-9]+|[0-9]+)[eE][+\-]?[0-9]+",
        matches=["1e10", "2.5E-3", "0.1e+2"],
        non_matches=["1", "e5", "1e", "", "1e10\n", " 1e10", "1e10 ", "٣e٣٣"],
        verbose=False,
    )
