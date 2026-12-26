from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import SUFFIXED_TEXT


def test_suffixed_text_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        SUFFIXED_TEXT('.py'),
        r".*\.py",
        matches=["main.py", ".py"],
        non_matches=["main.txt", "", "main.py\n", "main.py "],
        verbose=False,
    )
