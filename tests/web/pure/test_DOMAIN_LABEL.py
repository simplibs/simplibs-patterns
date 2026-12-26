from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.web import DOMAIN_LABEL


def test_domain_label_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        DOMAIN_LABEL,
        r"[a-zA-Z0-9](?:[a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?",
        matches=["example", "a", "my-site", "a1"],
        non_matches=["-a", "a-", "", "a_b", "example\n", " example", "example "],
        verbose=False,
    )
