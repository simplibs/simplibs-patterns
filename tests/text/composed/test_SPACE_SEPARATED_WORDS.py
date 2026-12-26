from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import SPACE_SEPARATED_WORDS


def test_space_separated_words_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        SPACE_SEPARATED_WORDS,
        r"\w+(?:\ \w+)*",
        matches=["hello", "a b c"],
        non_matches=["a  b", "a\tb", "", "hello\n", " hello", "hello "],
        verbose=False,
    )
