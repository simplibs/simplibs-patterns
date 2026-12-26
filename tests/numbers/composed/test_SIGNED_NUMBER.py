from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import SIGNED_NUMBER


def test_signed_number_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        SIGNED_NUMBER,
        r"[+\-]?(?:[0-9]+\.[0-9]+|[0-9]+)",
        matches=["7", "-7.5", "+0.1"],
        non_matches=["-", "7.", ".5", "", "7\n", " 7", "7 ", "٣"],
        verbose=False,
    )
