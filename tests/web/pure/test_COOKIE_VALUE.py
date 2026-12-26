from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.web import COOKIE_VALUE


def test_cookie_value_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        COOKIE_VALUE,
        r"[a-zA-Z0-9_\-.\~%+/=:]*",
        matches=["abc123", "a%20b", "dGVzdA==", ""],
        non_matches=["a b", "a;b", "a,b", "abc123\n", " abc123", "abc123 ", "ž", "é"],
        verbose=False,
    )
