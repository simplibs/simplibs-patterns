from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.web import URI


def test_uri_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        URI,
        r"[a-zA-Z][a-zA-Z0-9+\-.]*:\S+",
        matches=["mailto:a@b.com", "urn:isbn:1", "https://x.org/a"],
        non_matches=["nocolon", "http:", "1http:x", "", "mailto:a@b.com\n", " mailto:a@b.com", "mailto:a@b.com "],
        verbose=False,
    )
