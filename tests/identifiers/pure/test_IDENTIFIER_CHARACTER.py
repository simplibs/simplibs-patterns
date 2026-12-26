from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.identifiers import IDENTIFIER_CHARACTER


def test_identifier_character_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        IDENTIFIER_CHARACTER,
        "[a-zA-Z0-9_]",
        matches=["a", "Z", "5", "_"],
        non_matches=["-", "ab", " ", "", "a\n", " a", "a "],
        verbose=False,
    )
