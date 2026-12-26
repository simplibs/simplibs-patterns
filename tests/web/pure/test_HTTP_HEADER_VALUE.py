from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.web import HTTP_HEADER_VALUE


def test_http_header_value_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        HTTP_HEADER_VALUE,
        r"[\t -\~]*",
        matches=["text/html; charset=utf-8", ""],
        non_matches=["a\nb", "text/html; charset=utf-8\n", "text/html; charset=utf-٣"],
        verbose=False,
    )
