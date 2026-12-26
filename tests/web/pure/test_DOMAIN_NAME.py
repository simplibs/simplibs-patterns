from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.web import DOMAIN_NAME


def test_domain_name_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        DOMAIN_NAME,
        r"[a-zA-Z0-9](?:[a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?)+",
        matches=["example.com", "sub.example.co.uk"],
        non_matches=["localhost", "example.", "-a.com", ".com", "", "example.com\n", " example.com", "example.com "],
        verbose=False,
    )
