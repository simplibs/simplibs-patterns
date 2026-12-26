from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.characters import BRACKET


def test_bracket_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        BRACKET,
        r"[\[\]]",
        matches=["[", "]"],
        non_matches=["(", "[]", "", "[\n", " [", "[ "],
        verbose=False,
    )
