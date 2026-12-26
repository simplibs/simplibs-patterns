from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.characters import ESCAPED_CHARACTER


def test_escaped_character_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        ESCAPED_CHARACTER,
        r"\\(?:x[0-9a-fA-F]{2}|u[0-9a-fA-F]{4}|U[0-9a-fA-F]{8}|.)",
        matches=["\\.", "\\n", "\\xFF", "\\u1234"],
        non_matches=["\\x4", "\\", "n", "", "\\.\n", " \\.", "\\. "],
        verbose=False,
    )
