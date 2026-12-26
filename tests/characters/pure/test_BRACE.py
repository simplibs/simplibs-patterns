from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.characters import BRACE


def test_brace_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        BRACE,
        "[{}]",
        matches=["{", "}"],
        non_matches=["(", "{}", "", "{\n", " {", "{ "],
        verbose=False,
    )
