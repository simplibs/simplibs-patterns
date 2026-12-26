from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.web import QUERY_STRING


def test_query_string_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        QUERY_STRING,
        '\\?[a-zA-Z0-9_\\-.\\~%+]+=[a-zA-Z0-9_\\-.\\~%+,:@/]*(?:\\&[a-zA-Z0-9_\\-.\\~%+]+=[a-zA-Z0-9_\\-.\\~%+,:@/]*)*',
        matches=["?a=1&b=2", "?x="],
        non_matches=["a=1", "?", "?a", "", "?a=1&b=2\n", " ?a=1&b=2", "?a=1&b=2 "],
        verbose=False,
    )
