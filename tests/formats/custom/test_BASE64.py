from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.formats import BASE64


def test_base64_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        BASE64,
        "(?:[A-Za-z0-9+/]{4})+(?:[A-Za-z0-9+/]{2}={2}|[A-Za-z0-9+/]{3}=)?|[A-Za-z0-9+/]{2}={2}|[A-Za-z0-9+/]{3}=",
        matches=["aGVsbG8=", "aGVsbG8gd29ybGQ=", "QUJD", "YQ=="],
        non_matches=["aGVsbG8", "a", "not base64!", "", "aGVsbG8=\n", " aGVsbG8=", "aGVsbG8= ", "aGVsbG٣="],
        verbose=False,
    )
