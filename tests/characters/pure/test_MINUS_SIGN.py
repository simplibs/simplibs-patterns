from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.characters import MINUS_SIGN


def test_minus_sign_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        MINUS_SIGN,
        r"\-",
        matches=["-"],
        non_matches=["a", "--", "", "-\n", " -", "- "],
        verbose=False,
    )
