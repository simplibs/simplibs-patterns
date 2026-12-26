from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.dates import WEEK_DATE


def test_week_date_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        WEEK_DATE,
        r"[0-9]{4}\-W(?:0[1-9]|[1-4][0-9]|5[0-3])\-[1-7]",
        matches=["2026-W40-3", "1999-W01-1"],
        non_matches=[
            "2026-W54-1",
            "2026-40-3",
            "2026-W40-8",
            "",
            "2026-W40-3\n",
            " 2026-W40-3",
            "2026-W40-3 ",
            "٣٣٣٣-W٣٣-٣",
        ],
        verbose=False,
    )
