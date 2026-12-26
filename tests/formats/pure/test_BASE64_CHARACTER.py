from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.formats import BASE64_CHARACTER


def test_base64_character_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        BASE64_CHARACTER,
        "[A-Za-z0-9+/]",
        matches=["A", "z", "5", "+"],
        non_matches=["-", "_", "=", "", "A\n", " A", "A "],
        verbose=False,
    )
