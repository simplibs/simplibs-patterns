from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.characters import PERCENT


def test_percent_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        PERCENT,
        "%",
        matches=["%"],
        non_matches=["a", "%%", "", "%\n", " %", "% "],
        verbose=False,
    )
