from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.characters import UNICODE_LETTER


def test_unicode_letter_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        UNICODE_LETTER,
        r"[^\W\d_]",
        matches=["a", "é", "ž", "Ω"],
        non_matches=["1", "_", " ", "ab", "", "a\n", " a", "a "],
        verbose=False,
    )
