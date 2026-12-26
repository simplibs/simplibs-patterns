from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.structured import OPENING_DELIMITER


def test_opening_delimiter_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        OPENING_DELIMITER,
        r"[(\[{<]",
        matches=["(", "[", "{", "<"],
        non_matches=[")", "a", "([", "", "(\n", " (", "( "],
        verbose=False,
    )
