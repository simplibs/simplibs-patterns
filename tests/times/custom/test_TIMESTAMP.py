from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.times import TIMESTAMP


def test_timestamp_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        TIMESTAMP,
        r"[0-9]{4}\-(?:0[1-9]|1[0-2])\-(?:0[1-9]|[1-2][0-9]|3[01])[T ](?:[01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](?:\.[0-9]+)?(?:Z|[+\-](?:[01][0-9]|2[0-3]):[0-5][0-9])",
        matches=["2026-09-30T14:30:05Z", "2026-09-30T14:30:05+02:00"],
        non_matches=[
            "2026-09-30T14:30:05",
            "2026-09-30",
            "",
            "2026-09-30T14:30:05Z\n",
            " 2026-09-30T14:30:05Z",
            "2026-09-30T14:30:05Z ",
            "٣٣٣٣-٣٣-٣٣T٣٣:٣٣:٣٣Z",
        ],
        verbose=False,
    )
