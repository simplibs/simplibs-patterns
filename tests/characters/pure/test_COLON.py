from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.characters import COLON


def test_colon_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        COLON,
        ":",
        matches=[":"],
        non_matches=["a", "::", "", ":\n", " :", ": "],
        verbose=False,
    )
