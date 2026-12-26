from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.formats import BASE64_URL


def test_base64_url_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        BASE64_URL,
        r"[A-Za-z0-9\-_]+={0,2}",
        matches=["aGVsbG8", "a-b_c", "aGVsbG8="],
        non_matches=["a+b", "a/b", "", "aGVsbG8\n", " aGVsbG8", "aGVsbG8 ", "aGVsbG٣"],
        verbose=False,
    )
