from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.web import URL_FRAGMENT


def test_url_fragment_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        URL_FRAGMENT,
        r"\#(?:[a-zA-Z0-9\-._\~%/:@=!$\&'()*+,;]|\?)*",
        matches=["#top", "#section-2", "#"],
        non_matches=["top", "#a b", "", "#top\n", " #top", "#top "],
        verbose=False,
    )
