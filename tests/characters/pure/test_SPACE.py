from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.characters import SPACE


def test_space_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        SPACE,
        r"\ ",
        matches=[" "],
        non_matches=["a", "  ", "", " \n"],
        verbose=False,
    )
