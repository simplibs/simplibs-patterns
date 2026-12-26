from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.dates import US_DATE


def test_us_date_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        US_DATE,
        "(?:0[1-9]|1[0-2])/(?:0[1-9]|[1-2][0-9]|3[01])/[0-9]{4}",
        matches=["09/30/2026", "01/01/1999"],
        non_matches=[
            "30/09/2026",
            "9/30/2026",
            "2026/09/30",
            "",
            "09/30/2026\n",
            " 09/30/2026",
            "09/30/2026 ",
            "٣٣/٣٣/٣٣٣٣",
        ],
        verbose=False,
    )
