from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import LATITUDE


def test_latitude_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        LATITUDE,
        r"\-?(?:90(?:\.0+)?|[1-8]?[0-9](?:\.[0-9]+)?)",
        matches=["0", "45.5", "-33.865", "90"],
        non_matches=["90.5", "91", "-91", "45.", "", "0\n", " 0", "0 ", "٣"],
        verbose=False,
    )
