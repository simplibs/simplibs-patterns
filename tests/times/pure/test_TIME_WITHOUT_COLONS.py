from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.times import TIME_WITHOUT_COLONS


def test_time_without_colons_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        TIME_WITHOUT_COLONS,
        "(?:[01][0-9]|2[0-3])[0-5][0-9]",
        matches=["1430", "0000", "2359"],
        non_matches=["14:30", "2400", "143", "", "1430\n", " 1430", "1430 ", "٣٣٣٣"],
        verbose=False,
    )
