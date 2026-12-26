from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import WORD_LIST


def test_word_list_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        WORD_LIST,
        r"\w+(?:\s+\w+)*",
        matches=["hello", "hello big   world", "a\tb"],
        non_matches=["", "hello,world", " hello", "hello\n", "hello "],
        verbose=False,
    )
