from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.formats import ISBN13


def test_isbn13_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        ISBN13,
        "97[89][0-9]{10}",
        matches=["9780306406157", "9791234567896"],
        non_matches=[
            "9770306406157",
            "978030640615",
            "978-0306406157",
            "",
            "9780306406157\n",
            " 9780306406157",
            "9780306406157 ",
            "٣٣٣٣٣٣٣٣٣٣٣٣٣",
        ],
        verbose=False,
    )
