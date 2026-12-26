from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.characters import QUOTE


def test_quote_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        QUOTE,
        '[\'"]',
        matches=["'", '"'],
        non_matches=["a", "''", "", "'\n", " '", "' "],
        verbose=False,
    )
