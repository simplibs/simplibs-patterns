from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.dates import ORDINAL_DATE


def test_ordinal_date_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        ORDINAL_DATE,
        r"[0-9]{4}\-(?:00[1-9]|0[1-9][0-9]|[1-2][0-9]{2}|3[0-5][0-9]|36[0-6])",
        matches=["2026-273", "1999-001"],
        non_matches=["2026-000", "2026-367", "2026-27", "", "2026-273\n", " 2026-273", "2026-273 ", "٣٣٣٣-٣٣٣"],
        verbose=False,
    )
