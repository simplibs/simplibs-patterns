from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.web import HTTP_METHOD


def test_http_method_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        HTTP_METHOD,
        "GET|POST|PUT|PATCH|DELETE|HEAD|OPTIONS|TRACE|CONNECT",
        matches=["GET", "DELETE"],
        non_matches=["get", "FETCH", "", "GET\n", " GET", "GET "],
        verbose=False,
    )
