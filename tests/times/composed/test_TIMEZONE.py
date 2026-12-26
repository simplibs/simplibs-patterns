from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.times import TIMEZONE


def test_timezone_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        TIMEZONE,
        r"Z|[+\-](?:[01][0-9]|2[0-3]):[0-5][0-9]",
        matches=["Z", "+02:00", "-05:00"],
        non_matches=["z", "UTC", "+2", "", "Z\n", " Z", "Z "],
        verbose=False,
    )
