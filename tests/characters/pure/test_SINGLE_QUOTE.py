from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.characters import SINGLE_QUOTE


def test_single_quote_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        SINGLE_QUOTE,
        "'",
        matches=["'"],
        non_matches=["a", "''", "", "'\n", " '", "' "],
        verbose=False,
    )
