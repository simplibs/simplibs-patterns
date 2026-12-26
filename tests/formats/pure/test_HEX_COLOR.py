from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.formats import HEX_COLOR


def test_hex_color_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        HEX_COLOR,
        r"\#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})",
        matches=["#fff", "#1A2B3C"],
        non_matches=["#ffff", "fff", "#ggg", "", "#fff\n", " #fff", "#fff "],
        verbose=False,
    )
