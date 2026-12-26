from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.formats import ISBN10


def test_isbn10_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        ISBN10,
        "[0-9]{9}[0-9Xx]",
        matches=["0306406152", "080442957X"],
        non_matches=[
            "030640615",
            "03064061523",
            "0306-406152",
            "",
            "0306406152\n",
            " 0306406152",
            "0306406152 ",
            "٣٣٣٣٣٣٣٣٣٣",
        ],
        verbose=False,
    )
