from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.characters import DOT


def test_dot_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        DOT,
        r"\.",
        matches=["."],
        non_matches=["a", "..", "", ".\n", " .", ". "],
        verbose=False,
    )
