from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.characters import DASH


def test_dash_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        DASH,
        r"\-",
        matches=["-"],
        non_matches=["a", "--", "", "-\n", " -", "- "],
        verbose=False,
    )
