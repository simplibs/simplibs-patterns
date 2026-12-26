from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import PARENTHESIZED_TEXT


def test_parenthesized_text_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        PARENTHESIZED_TEXT,
        r"\([^()]*\)",
        matches=["(abc)", "()"],
        non_matches=["abc", "(a(b))", "(open", "", "(abc)\n", " (abc)", "(abc) "],
        verbose=False,
    )
