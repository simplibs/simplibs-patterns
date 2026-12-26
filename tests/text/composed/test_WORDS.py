from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import WORDS


def test_words_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        WORDS,
        r"\w+(?:\s+\w+)*",
        matches=["hello", "hello big   world", "a\tb"],
        non_matches=["", "hello,world", " hello", "hello\n", "hello "],
        verbose=False,
    )
