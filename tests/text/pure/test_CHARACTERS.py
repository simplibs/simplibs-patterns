from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import CHARACTERS


def test_characters_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        CHARACTERS,
        ".+",
        matches=["a", "Hello, world!"],
        non_matches=["", "a\n"],
        verbose=False,
    )
