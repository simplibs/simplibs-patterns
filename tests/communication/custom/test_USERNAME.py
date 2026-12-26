from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.communication import USERNAME


def test_username_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        USERNAME,
        r"[a-zA-Z0-9][a-zA-Z0-9._\-]{2,31}",
        matches=["john_doe", "user.name-1", "abc"],
        non_matches=["ab", "_user", "a b", "", "john_doe\n", " john_doe", "john_doe "],
        verbose=False,
    )
