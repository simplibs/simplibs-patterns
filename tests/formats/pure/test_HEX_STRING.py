from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.formats import HEX_STRING


def test_hex_string_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        HEX_STRING,
        "[0-9a-fA-F]+",
        matches=["deadBEEF", "00", "1f"],
        non_matches=["xyz", "", "0x1f", "deadBEEF\n", " deadBEEF", "deadBEEF "],
        verbose=False,
    )
