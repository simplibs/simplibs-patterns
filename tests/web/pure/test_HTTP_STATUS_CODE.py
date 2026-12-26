from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.web import HTTP_STATUS_CODE


def test_http_status_code_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        HTTP_STATUS_CODE,
        "[1-5][0-9]{2}",
        matches=["200", "404", "503"],
        non_matches=["99", "600", "20", "2000", "", "200\n", " 200", "200 ", "٣٣٣"],
        verbose=False,
    )
