from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.characters import DOUBLE_QUOTE


def test_double_quote_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        DOUBLE_QUOTE,
        '"',
        matches=['"'],
        non_matches=["a", '""', "", '"\n', ' "', '" '],
        verbose=False,
    )
