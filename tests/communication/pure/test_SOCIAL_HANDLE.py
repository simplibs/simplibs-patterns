from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.communication import SOCIAL_HANDLE


def test_social_handle_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        SOCIAL_HANDLE,
        "@[a-zA-Z_][a-zA-Z0-9_]*",
        matches=["@john", "@john_doe1"],
        non_matches=["john", "@", "@1abc", "", "@john\n", " @john", "@john "],
        verbose=False,
    )
