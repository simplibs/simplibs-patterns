from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.web import URL_SCHEME


def test_url_scheme_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        URL_SCHEME,
        r"[a-zA-Z][a-zA-Z0-9+\-.]*",
        matches=["http", "git+ssh", "a1"],
        non_matches=["1http", "-x", "", "http\n", " http", "http "],
        verbose=False,
    )
