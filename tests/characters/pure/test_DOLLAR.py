from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.characters import DOLLAR


def test_dollar_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        DOLLAR,
        r"\$",
        matches=["$"],
        non_matches=["a", "$$", "", "$\n", " $", "$ "],
        verbose=False,
    )
