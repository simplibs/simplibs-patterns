from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.formats import RGBA_COLOR


def test_rgba_color_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        RGBA_COLOR,
        r"rgba\((?:25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9][0-9]|[0-9])(?:,\ *(?:25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9][0-9]|[0-9])){2},\ *(?:0(?:\.[0-9]+)?|1(?:\.0+)?|\.[0-9]+)\)",
        matches=["rgba(255, 0, 0, 0.5)", "rgba(0,0,0,1)", "rgba(0,0,0,.25)"],
        non_matches=[
            "rgba(0,0,0)",
            "rgba(0,0,0,2)",
            "rgba(0,0,0,1.5)",
            "",
            "rgba(255, 0, 0, 0.5)\n",
            " rgba(255, 0, 0, 0.5)",
            "rgba(255, 0, 0, 0.5) ",
            "rgba(٣٣٣, ٣, ٣, ٣.٣)",
        ],
        verbose=False,
    )
