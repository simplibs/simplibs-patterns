from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import SIGNED_INTEGER


def test_signed_integer_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        SIGNED_INTEGER,
        r"[+\-]?[0-9]+",
        matches=["7", "-7", "+7"],
        non_matches=["-", "7-", "", "7\n", " 7", "7 ", "٣"],
        verbose=False,
    )
