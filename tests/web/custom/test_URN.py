from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.web import URN


def test_urn_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        URN,
        r"urn:[a-zA-Z0-9][a-zA-Z0-9\-]*:\S+",
        matches=["urn:isbn:0451450523", "urn:uuid:6e8bc430-9c3a-11d9-9669-0800200c9a66"],
        non_matches=[
            "urn:",
            "isbn:123",
            "urn:x",
            "",
            "urn:isbn:0451450523\n",
            " urn:isbn:0451450523",
            "urn:isbn:0451450523 ",
        ],
        verbose=False,
    )
