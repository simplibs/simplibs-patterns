from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.dates import YEAR


def test_year_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        YEAR,
        "[0-9]{4}",
        matches=["2026", "1999"],
        non_matches=["26", "20260", "", "2026\n", " 2026", "2026 ", "٣٣٣٣"],
        verbose=False,
    )
