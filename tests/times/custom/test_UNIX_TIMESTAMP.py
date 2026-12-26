from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.times import UNIX_TIMESTAMP


def test_unix_timestamp_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        UNIX_TIMESTAMP,
        "[0-9]{1,10}",
        matches=["0", "1790000000", "86400"],
        non_matches=["", "-1", "17900000000", "1.5", "0\n", " 0", "0 ", "٣"],
        verbose=False,
    )
