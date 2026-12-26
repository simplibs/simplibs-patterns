from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import WHOLE_WORD


def test_whole_word_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        WHOLE_WORD('Python'),
        r"\bPython\b",
        matches=["Python"],
        non_matches=["CPython", "Pythonic", "python", "", "Python\n", " Python", "Python "],
        verbose=False,
    )
