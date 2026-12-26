from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.characters import PUNCTUATION


def test_punctuation_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        PUNCTUATION,
        '[!"#%\\&\'()*,\\-./:;?@\\[\\\\\\]_{}]',
        matches=["!", ".", "_"],
        non_matches=["$", "+", "a", "", "!\n", " !", "! "],
        verbose=False,
    )
