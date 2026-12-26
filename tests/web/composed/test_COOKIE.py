from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.web import COOKIE


def test_cookie_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        COOKIE,
        "[a-zA-Z0-9!#$%\\&'*+\\-.\\^_`\\|\\~]+=[a-zA-Z0-9_\\-.\\~%+/=:]*",
        matches=["session=abc123", "flag="],
        non_matches=["=x", "name", "a b=c", "", "session=abc123\n", " session=abc123", "session=abc123 "],
        verbose=False,
    )
