from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.web import HTTP_HEADER


def test_http_header_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        HTTP_HEADER,
        r"[a-zA-Z0-9!#$%\&'*+\-.\^_`\|\~]+:\ *[\t -\~]*",
        matches=["Content-Type: text/html", "Host:example.com"],
        non_matches=["no header", "Name value", "", "Content-Type: text/html\n", " Content-Type: text/html"],
        verbose=False,
    )
