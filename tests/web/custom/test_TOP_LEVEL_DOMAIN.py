from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.web import TOP_LEVEL_DOMAIN


def test_top_level_domain_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        TOP_LEVEL_DOMAIN,
        "[a-zA-Z]{2,63}",
        matches=["com", "cz", "museum"],
        non_matches=["c", "123", "co.uk", "", "com\n", " com", "com "],
        verbose=False,
    )
