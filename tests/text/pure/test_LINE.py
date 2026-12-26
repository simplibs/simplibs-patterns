from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import LINE


def test_line_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        LINE,
        ".*",
        matches=["", "one line", "a b c"],
        non_matches=["a\nb", "\n"],
        verbose=False,
    )
