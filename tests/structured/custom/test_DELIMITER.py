from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.structured import DELIMITER


def test_delimiter_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        DELIMITER,
        r"[,;\|\t ]",
        matches=[",", ";", "|", "\t", " "],
        non_matches=["a", "::", "", ",\n", " ,", ", "],
        verbose=False,
    )
