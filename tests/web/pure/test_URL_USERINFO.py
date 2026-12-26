from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.web import URL_USERINFO


def test_url_userinfo_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        URL_USERINFO,
        r"[a-zA-Z0-9_\-.:\~%]+",
        matches=["user", "user:pass"],
        non_matches=["", "a@b", "a b", "user\n", " user", "user ", "žofie", "é"],
        verbose=False,
    )
