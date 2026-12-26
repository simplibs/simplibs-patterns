from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.characters import SLASH


def test_slash_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        SLASH,
        "/",
        matches=["/"],
        non_matches=["a", "//", "", "/\n", " /", "/ "],
        verbose=False,
    )
