from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.characters import COMMA


def test_comma_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        COMMA,
        ",",
        matches=[","],
        non_matches=["a", ",,", "", ",\n", " ,", ", "],
        verbose=False,
    )
