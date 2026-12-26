from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.identifiers import IDENTIFIER_WITH_SUFFIX


def test_identifier_with_suffix_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        IDENTIFIER_WITH_SUFFIX('_id'),
        "[a-zA-Z_][a-zA-Z0-9_]*_id",
        matches=["user_id", "order_id"],
        non_matches=["_id", "user", "", "user_id\n", " user_id", "user_id "],
        verbose=False,
    )
