from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.identifiers import IDENTIFIER_WITH_PREFIX


def test_identifier_with_prefix_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        IDENTIFIER_WITH_PREFIX('get_'),
        "get_[a-zA-Z_][a-zA-Z0-9_]*",
        matches=["get_value", "get_x1"],
        non_matches=["get_", "value", "", "get_value\n", " get_value", "get_value "],
        verbose=False,
    )
