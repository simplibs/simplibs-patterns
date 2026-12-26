from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.web import SUBDOMAIN


def test_subdomain_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        SUBDOMAIN,
        r"[a-zA-Z0-9](?:[a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?",
        matches=["example", "a", "my-site", "a1"],
        non_matches=["-a", "a-", "", "a_b", "example\n", " example", "example "],
        verbose=False,
    )
