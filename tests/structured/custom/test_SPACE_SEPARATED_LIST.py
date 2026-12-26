from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.structured import SPACE_SEPARATED_LIST


def test_space_separated_list_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        SPACE_SEPARATED_LIST,
        r"[^ ]+(?:\ [^ ]+)*",
        matches=["a b c", "single"],
        non_matches=["", "a  b", " a b c", "a b c "],
        verbose=False,
    )
