from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.characters import SPECIAL_CHARACTER


def test_special_character_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        SPECIAL_CHARACTER,
        '[!"#%\\&\'()*,\\-./:;?@\\[\\\\\\]_{}]|[$+<=>\\^`\\|\\~]',
        matches=["!", "$", "~"],
        non_matches=["a", "5", " ", "", "!\n", " !", "! "],
        verbose=False,
    )
