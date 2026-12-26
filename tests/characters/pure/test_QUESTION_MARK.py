from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.characters import QUESTION_MARK


def test_question_mark_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        QUESTION_MARK,
        r"\?",
        matches=["?"],
        non_matches=["a", "??", "", "?\n", " ?", "? "],
        verbose=False,
    )
