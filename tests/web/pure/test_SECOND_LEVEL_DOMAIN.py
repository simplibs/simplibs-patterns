from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.web import SECOND_LEVEL_DOMAIN


def test_second_level_domain_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        SECOND_LEVEL_DOMAIN,
        r"[a-zA-Z0-9](?:[a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?",
        matches=["example", "a", "my-site", "a1"],
        non_matches=["-a", "a-", "", "a_b", "example\n", " example", "example "],
        verbose=False,
    )
