from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import CHARACTER


def test_character_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        CHARACTER,
        ".",
        matches=["a", "!", " "],
        non_matches=["", "ab", "a\n", " a", "a "],
        verbose=False,
    )
