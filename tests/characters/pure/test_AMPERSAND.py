from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.characters import AMPERSAND


def test_ampersand_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        AMPERSAND,
        r"\&",
        matches=["&"],
        non_matches=["a", "&&", "", "&\n", " &", "& "],
        verbose=False,
    )
