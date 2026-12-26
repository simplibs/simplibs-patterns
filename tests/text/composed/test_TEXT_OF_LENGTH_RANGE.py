from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import TEXT_OF_LENGTH_RANGE


def test_text_of_length_range_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        TEXT_OF_LENGTH_RANGE(2, 4),
        ".{2,4}",
        matches=["ab", "abcd"],
        non_matches=["a", "abcde", "", "ab\n"],
        verbose=False,
    )
