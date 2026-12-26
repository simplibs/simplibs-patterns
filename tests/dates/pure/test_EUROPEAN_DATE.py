from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.dates import EUROPEAN_DATE


def test_european_date_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        EUROPEAN_DATE,
        r"(?:0[1-9]|[1-2][0-9]|3[01])\.(?:0[1-9]|1[0-2])\.[0-9]{4}",
        matches=["30.09.2026", "01.01.1999"],
        non_matches=[
            "30.9.2026",
            "2026-09-30",
            "32.01.2026",
            "",
            "30.09.2026\n",
            " 30.09.2026",
            "30.09.2026 ",
            "٣٣.٣٣.٣٣٣٣",
        ],
        verbose=False,
    )
