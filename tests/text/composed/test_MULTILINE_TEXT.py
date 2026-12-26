from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import MULTILINE_TEXT


def test_multiline_text_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        MULTILINE_TEXT,
        r".*(?:\n.*)+",
        matches=["a\nb", "a\n\nb", "x\ny\nz"],
        non_matches=["single line", ""],
        verbose=False,
    )
