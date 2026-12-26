from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import BRACED_TEXT


def test_braced_text_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        BRACED_TEXT,
        r"\{[^{}]*\}",
        matches=["{abc}", "{}"],
        non_matches=["abc", "{a{b}}", "{open", "", "{abc}\n", " {abc}", "{abc} "],
        verbose=False,
    )
