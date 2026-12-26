from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import TEXT_OF_LENGTH


def test_text_of_length_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        TEXT_OF_LENGTH(3),
        ".{3}",
        matches=["abc", "123"],
        non_matches=["ab", "abcd", "", "abc\n", " abc", "abc "],
        verbose=False,
    )
