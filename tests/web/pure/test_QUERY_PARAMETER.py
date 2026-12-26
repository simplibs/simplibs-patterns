from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.web import QUERY_PARAMETER


def test_query_parameter_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        QUERY_PARAMETER,
        r"[a-zA-Z0-9_\-.\~%+]+=[a-zA-Z0-9_\-.\~%+,:@/]*",
        matches=["page=2", "q=hello+world", "flag="],
        non_matches=["=x", "a b=1", "a=b&c=d", "", "page=2\n", " page=2", "page=2 ", "é=1", "a=ž"],
        verbose=False,
    )
