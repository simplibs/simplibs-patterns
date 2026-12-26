from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.web import COOKIE_NAME


def test_cookie_name_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        COOKIE_NAME,
        r"[a-zA-Z0-9!#$%\&'*+\-.\^_`\|\~]+",
        matches=["Content-Type", "X-Request-ID", "Host"],
        non_matches=["Content Type", "Name:", "", "Content-Type\n", " Content-Type", "Content-Type "],
        verbose=False,
    )
