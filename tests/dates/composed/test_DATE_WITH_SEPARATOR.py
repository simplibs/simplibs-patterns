from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.dates import DATE_WITH_SEPARATOR


def test_date_with_separator_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        DATE_WITH_SEPARATOR('/'),
        "[0-9]{4}/(?:0[1-9]|1[0-2])/(?:0[1-9]|[1-2][0-9]|3[01])",
        matches=["2026/09/30"],
        non_matches=["2026-09-30", "2026/9/30", "", "2026/09/30\n", " 2026/09/30", "2026/09/30 ", "٣٣٣٣/٣٣/٣٣"],
        verbose=False,
    )
