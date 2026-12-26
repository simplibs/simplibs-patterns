from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import LONGITUDE


def test_longitude_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        LONGITUDE,
        r"\-?(?:180(?:\.0+)?|1[0-7][0-9](?:\.[0-9]+)?|[1-9]?[0-9](?:\.[0-9]+)?)",
        matches=["0", "14.42", "-122.4194", "180"],
        non_matches=["180.5", "181", "-181", "14.", "", "0\n", " 0", "0 ", "٣"],
        verbose=False,
    )
