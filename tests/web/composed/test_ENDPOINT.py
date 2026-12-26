from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.web import ENDPOINT


def test_endpoint_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        ENDPOINT,
        r"/[a-zA-Z0-9\-._\~%/:@=!$\&'()*+,;]*",
        matches=["/", "/a/b.html", "/path/to/file"],
        non_matches=["a/b", "/a?b", "/a b", "", "/\n", " /", "/ "],
        verbose=False,
    )
