from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import OCTAL


def test_octal_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        OCTAL,
        "0[oO][0-7]+",
        matches=["0o17", "0O7"],
        non_matches=["0o", "0o8", "17", "", "0o17\n", " 0o17", "0o17 ", "٣o٣٣"],
        verbose=False,
    )
