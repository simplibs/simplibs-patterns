from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import NEGATIVE


def test_negative_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        NEGATIVE,
        r"\-0*[1-9][0-9]*",
        matches=["-5", "-007", "-100"],
        non_matches=["5", "-0", "0", "-5.5", "", "-5\n", " -5", "-5 ", "-٣"],
        verbose=False,
    )
