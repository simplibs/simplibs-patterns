from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.numbers import HEX


def test_hex_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        HEX,
        "0[xX][0-9a-fA-F]+",
        matches=["0xFF", "0X1a"],
        non_matches=["0x", "0xG", "FF", "", "0xFF\n", " 0xFF", "0xFF ", "٣xFF"],
        verbose=False,
    )
