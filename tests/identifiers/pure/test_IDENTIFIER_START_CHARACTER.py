from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.identifiers import IDENTIFIER_START_CHARACTER


def test_identifier_start_character_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        IDENTIFIER_START_CHARACTER,
        "[a-zA-Z_]",
        matches=["a", "Z", "_"],
        non_matches=["1", "-", "ab", "", "a\n", " a", "a "],
        verbose=False,
    )
