from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.communication import SUBJECT


def test_subject_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        SUBJECT,
        ".+",
        matches=["a", "Hello, world!"],
        non_matches=["", "a\n"],
        verbose=False,
    )
