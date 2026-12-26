from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.identifiers import ATTRIBUTE_NAME


def test_attribute_name_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        ATTRIBUTE_NAME,
        "[a-zA-Z_][a-zA-Z0-9_]*",
        matches=["name", "_private", "snake_case_2", "X"],
        non_matches=["2fast", "with-dash", "", "a b", "name\n", " name", "name "],
        verbose=False,
    )
