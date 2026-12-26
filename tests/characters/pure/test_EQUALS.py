from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.characters import EQUALS


def test_equals_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        EQUALS,
        "=",
        matches=["="],
        non_matches=["a", "==", "", "=\n", " =", "= "],
        verbose=False,
    )
