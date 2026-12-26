from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.characters import OCTAL_DIGIT


def test_octal_digit_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        OCTAL_DIGIT,
        "[0-7]",
        matches=["0", "7"],
        non_matches=["8", "a", "07", "", "0\n", " 0", "0 ", "٣"],
        verbose=False,
    )
