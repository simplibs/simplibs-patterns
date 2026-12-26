from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.web import FRAGMENT_IDENTIFIER


def test_fragment_identifier_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        FRAGMENT_IDENTIFIER,
        r"(?:[a-zA-Z0-9\-._\~%/:@=!$\&'()*+,;]|\?)*",
        matches=["section-2", "top", ""],
        non_matches=["a b", "#x", "section-2\n", " section-2", "section-2 ", "section-٣"],
        verbose=False,
    )
