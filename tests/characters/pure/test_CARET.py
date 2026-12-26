from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.characters import CARET


def test_caret_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        CARET,
        r"\^",
        matches=["^"],
        non_matches=["a", "^^", "", "^\n", " ^", "^ "],
        verbose=False,
    )
