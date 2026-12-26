from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.characters import UNDERSCORE


def test_underscore_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        UNDERSCORE,
        "_",
        matches=["_"],
        non_matches=["a", "__", "", "_\n", " _", "_ "],
        verbose=False,
    )
