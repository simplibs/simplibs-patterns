from typing import Any
from simplibs.regex.testing import assert_pattern
from simplibs.patterns.text import TEXT_UNTIL


def test_text_until_matches_only_its_form(subtests: Any) -> None:
    assert_pattern(
        subtests,
        TEXT_UNTIL('='),
        "(?:(?!=).)*",
        matches=["key", "abc"],
        non_matches=["key\n"],
        verbose=False,
    )
