from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.structured import TAB_SEPARATED_LIST


def test_tab_separated_list_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        TAB_SEPARATED_LIST,
        r"[^\t]+(?:\t[^\t]+)*",
        matches=["a\tb\tc", "single"],
        non_matches=["", "a\t\tb"],
        verbose=False,
    )
