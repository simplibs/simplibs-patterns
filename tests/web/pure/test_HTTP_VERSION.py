from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.web import HTTP_VERSION


def test_http_version_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        HTTP_VERSION,
        r"HTTP/(?:[0-9]\.[0-9]|[23])",
        matches=["HTTP/1.1", "HTTP/2", "HTTP/3"],
        non_matches=["HTTP/", "HTTP 1.1", "HTTP/1", "", "HTTP/1.1\n", " HTTP/1.1", "HTTP/1.1 ", "HTTP/٣.٣"],
        verbose=False,
    )
