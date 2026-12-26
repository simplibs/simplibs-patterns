from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.structured import CLOSING_DELIMITER


def test_closing_delimiter_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        CLOSING_DELIMITER,
        r"[)\]}>]",
        matches=[")", "]", "}", ">"],
        non_matches=["(", "a", "])", "", ")\n", " )", ") "],
        verbose=False,
    )
