from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.web import URL_CHARACTER


def test_url_character_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        URL_CHARACTER,
        r"[a-zA-Z0-9\-._\~%/:@=!$\&'()*+,;]",
        matches=["a", "/", "%", "~"],
        non_matches=["?", "#", " ", "ab", "", "a\n", " a", "a "],
        verbose=False,
    )
