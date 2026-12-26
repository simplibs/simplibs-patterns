from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.identifiers import KEY


def test_key_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        KEY,
        "[a-zA-Z_][a-zA-Z0-9_]*",
        matches=["name", "_private", "snake_case_2", "X"],
        non_matches=["2fast", "with-dash", "", "a b", "name\n", " name", "name "],
        verbose=False,
    )
