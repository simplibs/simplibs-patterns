from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import DOUBLE_QUOTED_TEXT


def test_double_quoted_text_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        DOUBLE_QUOTED_TEXT,
        '"[^"]*"',
        matches=['"hello"', '""'],
        non_matches=["hello", '"a"b"', '"open', "", '"hello"\n', ' "hello"', '"hello" '],
        verbose=False,
    )
