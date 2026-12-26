from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.characters import SIGN


def test_sign_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        SIGN,
        r"[+\-]",
        matches=["+", "-"],
        non_matches=["a", "+-", "", "+\n", " +", "+ "],
        verbose=False,
    )
