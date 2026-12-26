from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.characters import PARENTHESIS


def test_parenthesis_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        PARENTHESIS,
        "[()]",
        matches=["(", ")"],
        non_matches=["[", "()", "", "(\n", " (", "( "],
        verbose=False,
    )
