from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.identifiers import ELEMENT_NAME


def test_element_name_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        ELEMENT_NAME,
        r"[a-zA-Z][a-zA-Z0-9\-]*",
        matches=["div", "h1", "my-element"],
        non_matches=["1div", "-x", "", "a_b", "div\n", " div", "div "],
        verbose=False,
    )
