from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import COMMA_SEPARATED_TEXT


def test_comma_separated_text_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        COMMA_SEPARATED_TEXT,
        r"\w+(?:,\w+)*",
        matches=["a", "a,b,c", "one,two"],
        non_matches=["a, b", "a,,b", "a,", "", "a\n", " a", "a "],
        verbose=False,
    )
