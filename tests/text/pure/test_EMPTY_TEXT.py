from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import EMPTY_TEXT


def test_empty_text_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        EMPTY_TEXT,
        ".{0}",
        matches=[""],
        non_matches=["a", " ", "\n"],
        verbose=False,
    )
