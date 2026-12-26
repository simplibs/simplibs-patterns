from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.structured import SEMICOLON_SEPARATED_LIST


def test_semicolon_separated_list_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        SEMICOLON_SEPARATED_LIST,
        "[^;]+(?:;[^;]+)*",
        matches=["a;b;c", "single"],
        non_matches=["", "a;;b"],
        verbose=False,
    )
