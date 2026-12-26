from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.web import HOSTNAME


def test_hostname_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        HOSTNAME,
        r"[a-zA-Z0-9](?:[a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?)*",
        matches=["localhost", "example.com", "my-server.local"],
        non_matches=["-a", "a..b", "", "localhost\n", " localhost", "localhost "],
        verbose=False,
    )
