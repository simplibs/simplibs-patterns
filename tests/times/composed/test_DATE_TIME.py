from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.times import DATE_TIME


def test_date_time_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        DATE_TIME,
        r"[0-9]{4}\-(?:0[1-9]|1[0-2])\-(?:0[1-9]|[1-2][0-9]|3[01])[T ](?:[01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](?:\.[0-9]+)?",
        matches=["2026-09-30T14:30:05", "2026-09-30 14:30:05.5"],
        non_matches=[
            "2026-09-30",
            "14:30:05",
            "2026-09-30T14:30",
            "",
            "2026-09-30T14:30:05\n",
            " 2026-09-30T14:30:05",
            "2026-09-30T14:30:05 ",
            "٣٣٣٣-٣٣-٣٣T٣٣:٣٣:٣٣",
        ],
        verbose=False,
    )
