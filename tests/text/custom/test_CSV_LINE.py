from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import CSV_LINE


def test_csv_line_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        CSV_LINE,
        r"[^,\r\n]*(?:,[^,\r\n]*)*",
        matches=["a,b,c", "a,,c", "single", ""],
        non_matches=["a\nb", "a,b,c\n"],
        verbose=False,
    )
