from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.formats import ISBN


def test_isbn_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        ISBN,
        "97[89][0-9]{10}|[0-9]{9}[0-9Xx]",
        matches=["9780306406157", "0306406152"],
        non_matches=["12345", "", "9780306406157\n", " 9780306406157", "9780306406157 ", "٣٣٣٣٣٣٣٣٣٣٣٣٣"],
        verbose=False,
    )
