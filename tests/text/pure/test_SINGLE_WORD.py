from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import SINGLE_WORD


def test_single_word_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        SINGLE_WORD,
        r"\w+",
        matches=["Python", "snake_case", "abc123"],
        non_matches=["two words", "", "a-b", "Python\n", " Python", "Python "],
        verbose=False,
    )
