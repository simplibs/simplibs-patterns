from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import NON_EMPTY_TEXT


def test_non_empty_text_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        NON_EMPTY_TEXT,
        ".+",
        matches=["a", "Hello, world!"],
        non_matches=["", "a\n"],
        verbose=False,
    )
