from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.times import TIMEZONE_OFFSET


def test_timezone_offset_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        TIMEZONE_OFFSET,
        r"[+\-](?:[01][0-9]|2[0-3]):[0-5][0-9]",
        matches=["+02:00", "-05:30", "+00:00"],
        non_matches=["02:00", "+2:00", "+24:00", "+0200", "", "+02:00\n", " +02:00", "+02:00 ", "+٣٣:٣٣"],
        verbose=False,
    )
