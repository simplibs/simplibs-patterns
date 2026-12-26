from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.characters import TILDE


def test_tilde_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        TILDE,
        r"\~",
        matches=["~"],
        non_matches=["a", "~~", "", "~\n", " ~", "~ "],
        verbose=False,
    )
