from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.web import URL_QUERY


def test_url_query_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        URL_QUERY,
        r"\?(?:[a-zA-Z0-9\-._\~%/:@=!$\&'()*+,;]|\?)*",
        matches=["?a=1&b=2", "?"],
        non_matches=["a=1", "?a b", "?#x", "", "?a=1&b=2\n", " ?a=1&b=2", "?a=1&b=2 ", "?a=٣&b=٣"],
        verbose=False,
    )
