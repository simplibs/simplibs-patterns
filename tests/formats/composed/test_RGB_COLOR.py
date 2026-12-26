from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.formats import RGB_COLOR


def test_rgb_color_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        RGB_COLOR,
        r"rgb\((?:25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9][0-9]|[0-9])(?:,\ *(?:25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9][0-9]|[0-9])){2}\)",
        matches=["rgb(255, 0, 0)", "rgb(0,0,0)"],
        non_matches=[
            "rgb(256,0,0)",
            "rgb(1,2)",
            "rgba(0,0,0,1)",
            "",
            "rgb(255, 0, 0)\n",
            " rgb(255, 0, 0)",
            "rgb(255, 0, 0) ",
            "rgb(٣٣٣, ٣, ٣)",
        ],
        verbose=False,
    )
