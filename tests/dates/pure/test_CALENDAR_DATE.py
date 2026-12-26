from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.dates import CALENDAR_DATE


def test_calendar_date_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        CALENDAR_DATE,
        r"[0-9]{4}\-(?:0[1-9]|1[0-2])\-(?:0[1-9]|[1-2][0-9]|3[01])",
        matches=["2026-09-30", "1999-01-01"],
        non_matches=[
            "2026-9-30",
            "30.09.2026",
            "2026-13-01",
            "2026-00-10",
            "",
            "2026-09-30\n",
            " 2026-09-30",
            "2026-09-30 ",
            "٣٣٣٣-٣٣-٣٣",
        ],
        verbose=False,
    )
