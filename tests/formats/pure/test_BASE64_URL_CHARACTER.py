from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.formats import BASE64_URL_CHARACTER


def test_base64_url_character_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        BASE64_URL_CHARACTER,
        r"[A-Za-z0-9\-_]",
        matches=["A", "z", "5", "-"],
        non_matches=["+", "/", "=", "", "A\n", " A", "A "],
        verbose=False,
    )
