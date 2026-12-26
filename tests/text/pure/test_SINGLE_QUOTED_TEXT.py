from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import SINGLE_QUOTED_TEXT


def test_single_quoted_text_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        SINGLE_QUOTED_TEXT,
        "'[^']*'",
        matches=["'hello'", "''"],
        non_matches=["hello", "'a'b'", "'open", "", "'hello'\n", " 'hello'", "'hello' "],
        verbose=False,
    )
