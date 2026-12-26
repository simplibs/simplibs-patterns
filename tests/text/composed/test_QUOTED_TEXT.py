from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import QUOTED_TEXT


def test_quoted_text_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        QUOTED_TEXT,
        '\'[^\']*\'|"[^"]*"',
        matches=["'hi'", '"hi"'],
        non_matches=["hi", '\'hi"', "", "'hi'\n", " 'hi'", "'hi' "],
        verbose=False,
    )
